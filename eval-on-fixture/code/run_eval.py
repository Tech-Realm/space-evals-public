#!/usr/bin/env python3
"""Score model outputs against a case set.

usage: run_eval.py --cases cases.jsonl (--outputs outputs.jsonl | --ollama MODEL | --cmd "shell cmd reading the prompt on stdin")
                   [--min-score 0.8] [--report report.json]
cases.jsonl: {"id", "prompt", "scorer": exact|contains|regex|json_keys|number, "expect": str|list, "tol"?: float}
outputs.jsonl: {"id", "output"}
Prints "score 0.75 (3/4)"; exit 1 if below --min-score.
"""
import argparse, json, re, subprocess, sys, urllib.request


def score(case, out):
    s, exp = case.get("scorer", "contains"), case.get("expect")
    o = (out or "").strip()
    if s == "exact":
        return o.lower() == str(exp).strip().lower()
    if s == "contains":
        exps = exp if isinstance(exp, list) else [exp]
        return all(str(e).lower() in o.lower() for e in exps)
    if s == "regex":
        return re.search(exp, o) is not None
    if s == "json_keys":
        m = re.search(r"\{[\s\S]*\}", o)
        try:
            d = json.loads(m.group(0)) if m else None
        except ValueError:
            return False
        return isinstance(d, dict) and all(k in d for k in exp)
    if s == "number":
        m = re.findall(r"-?\d+(?:\.\d+)?", o.replace(",", ""))
        return bool(m) and abs(float(m[-1]) - float(exp)) <= float(case.get("tol", 0))
    raise SystemExit("unknown scorer %s" % s)


def ollama(model, prompt):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0, "seed": 7}}).encode()
    r = urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/generate", body, {"Content-Type": "application/json"}), timeout=300)
    return json.load(r)["response"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", required=True)
    ap.add_argument("--outputs")
    ap.add_argument("--ollama")
    ap.add_argument("--cmd")
    ap.add_argument("--min-score", type=float, default=0.0)
    ap.add_argument("--report")
    a = ap.parse_args()
    cases = [json.loads(l) for l in open(a.cases) if l.strip()]
    outs = {}
    if a.outputs:
        outs = {d["id"]: d["output"] for d in (json.loads(l) for l in open(a.outputs) if l.strip())}
    rows = []
    for c in cases:
        if a.outputs:
            o = outs.get(c["id"], "")
        elif a.ollama:
            o = ollama(a.ollama, c["prompt"])
        elif a.cmd:
            o = subprocess.run(a.cmd, shell=True, input=c["prompt"], capture_output=True, text=True, timeout=300).stdout
        else:
            sys.exit("need --outputs, --ollama or --cmd")
        ok = score(c, o)
        rows.append({"id": c["id"], "ok": ok, "output": o[:500]})
        print("%s %s" % ("PASS" if ok else "FAIL", c["id"]))
    n = sum(r["ok"] for r in rows)
    sc = n / len(rows) if rows else 0.0
    if a.report:
        json.dump({"score": sc, "passed": n, "total": len(rows), "rows": rows}, open(a.report, "w"), indent=1)
    print("score %.2f (%d/%d)" % (sc, n, len(rows)))
    sys.exit(1 if sc < a.min_score else 0)


if __name__ == "__main__":
    main()
