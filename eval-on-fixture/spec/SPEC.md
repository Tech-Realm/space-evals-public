# eval-on-fixture

## Goal

A repeatable score for a model on a fixed case set, with per-case PASS/FAIL and a JSON report.

## Steps

1. Write cases.jsonl (20-200 cases; pick the scorer per case: exact, contains, regex, json_keys, number).
2. Run against the model: `--ollama <model>`, `--cmd '<cli reading stdin>'`, or `--outputs` for recorded answers.
3. Save `--report base.json` for the current model; run again for the candidate.
4. Use regression-gate-before-ship to decide.

## Edge cases

- Temperature 0 and a fixed seed for Ollama; still expect small drift across Ollama versions.
- number scorer takes the last number in the output; add tol for floats.

## Don'ts

- Don't tune the model on the eval cases.
- Don't put customer data in cases.
