#!/usr/bin/env python3
"""Regression gate: compare two eval reports (run_eval.py --report) and refuse to ship when the candidate regresses.

usage: gate.py base.json candidate.json [--max-drop 0.02] [--no-new-fails]
exit 0 ship | 1 block. Prints the per-case changes.
"""
import json, sys

b, c = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
max_drop = float(sys.argv[sys.argv.index("--max-drop") + 1]) if "--max-drop" in sys.argv else 0.02
bo = {r["id"]: r["ok"] for r in b["rows"]}
newly_failed = [r["id"] for r in c["rows"] if bo.get(r["id"]) and not r["ok"]]
fixed = [r["id"] for r in c["rows"] if r["ok"] and bo.get(r["id"]) is False]
print("base %.2f -> candidate %.2f; fixed %s; newly failed %s" % (b["score"], c["score"], fixed or "-", newly_failed or "-"))
if c["score"] < b["score"] - max_drop:
    print("BLOCK: score dropped more than %.2f" % max_drop)
    sys.exit(1)
if "--no-new-fails" in sys.argv and newly_failed:
    print("BLOCK: cases that passed before now fail")
    sys.exit(1)
print("SHIP")
