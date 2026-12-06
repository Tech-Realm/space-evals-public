#!/usr/bin/env python3
"""LLM-as-judge with a rubric. Offline (--replies) or live through local Ollama (--ollama MODEL).

usage: judge.py --cases judge_cases.jsonl --rubric rubric.txt (--replies replies.jsonl | --ollama MODEL) [--min-mean 3]
judge_cases.jsonl: {"id", "question", "answer"}; replies.jsonl: {"id", "reply"} (recorded judge replies)
The judge must answer with lines "SCORE: <1-5>" and "REASON: ...". Unparseable replies count as failures.
Prints "mean 3.67 over 3 (parse failures 0)".
"""
import argparse, json, re, sys, urllib.request

PROMPT = """You are a strict grader. Rubric:
{rubric}

Question: {question}
Answer to grade: {answer}

Reply with exactly two lines:
SCORE: <integer 1-5>
REASON: <one sentence>"""


def parse(reply):
    m = re.search(r"SCORE:\s*([1-5])\b", reply or "")
    return int(m.group(1)) if m else None


def ollama(model, prompt):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0, "seed": 7}}).encode()
    return json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/generate", body,
                                                                   {"Content-Type": "application/json"}), timeout=300))["response"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", required=True)
    ap.add_argument("--rubric", required=True)
    ap.add_argument("--replies")
    ap.add_argument("--ollama")
    ap.add_argument("--min-mean", type=float, default=0)
    ap.add_argument("--show-prompt", action="store_true")
    a = ap.parse_args()
    rubric = open(a.rubric).read().strip()
    cases = [json.loads(l) for l in open(a.cases) if l.strip()]
    rep = {}
    if a.replies:
        rep = {d["id"]: d["reply"] for d in (json.loads(l) for l in open(a.replies) if l.strip())}
    scores, fails = [], 0
    for c in cases:
        p = PROMPT.format(rubric=rubric, question=c["question"], answer=c["answer"])
        if a.show_prompt:
            print(p)
        r = rep.get(c["id"]) if a.replies else ollama(a.ollama, p)
        s = parse(r)
        if s is None:
            fails += 1
            print("UNPARSED %s" % c["id"])
            continue
        scores.append(s)
        print("%s %d" % (c["id"], s))
    mean = sum(scores) / len(scores) if scores else 0
    print("mean %.2f over %d (parse failures %d)" % (mean, len(scores), fails))
    sys.exit(1 if (mean < a.min_mean or fails) else 0)


if __name__ == "__main__":
    main()
