# Evidence: eval-on-fixture

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check eval-on-fixture`.

## Checks

```yaml
checks:
  - name: score-recorded
    run: "python3 $LP_PACK_DIR/code/run_eval.py --cases $LP_PACK_DIR/outcome/fixtures/cases.jsonl --outputs $LP_PACK_DIR/outcome/fixtures/outputs.jsonl"
    expect_regex: "score 0\\.75 \\(3/4\\)"
  - name: threshold-blocks
    run: "python3 $LP_PACK_DIR/code/run_eval.py --cases $LP_PACK_DIR/outcome/fixtures/cases.jsonl --outputs $LP_PACK_DIR/outcome/fixtures/outputs.jsonl --min-score 0.9"
    expect_exit: 1
  - name: live-ollama-llama3b
    description: "local Ollama with llama3.2:3b (free)"
    run: "python3 $LP_PACK_DIR/code/run_eval.py --cases $LP_PACK_DIR/outcome/fixtures/cases.jsonl --ollama llama3.2:3b --min-score 0.5"
    expect_regex: "score (0\\.[5-9]\\d|1\\.00)"
    timeout: 600
rubric:
  - "Output matches spec/SPEC.md Goal."
```

## Version 0.1.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:28:26 | ollama-local | default | darwin-a8f040c2 | PASS | 6.37 |
| 2026-12-04T10:12:44 | ollama-local | default | darwin-a8f040c2 | PASS | 40.32 |
| 2026-12-04T17:58:13 | ollama-local | default | darwin-a8f040c2 | PASS | 48.89 |
| 2026-12-04T17:58:55 | ollama-local | default | darwin-a8f040c2 | PASS | 41.77 |
| 2026-12-04T17:59:32 | ollama-local | default | darwin-a8f040c2 | PASS | 37.65 |
| 2026-12-04T18:10:30 | ollama-local | default | darwin-a8f040c2 | PASS | 82.6 |
| 2026-12-04T18:11:40 | ollama-local | default | darwin-a8f040c2 | PASS | 70.45 |
| 2026-12-04T18:12:10 | ollama-local | default | darwin-a8f040c2 | PASS | 29.09 |

## Inputs (fixtures)

- `outcome/fixtures/cases.jsonl`
- `outcome/fixtures/outputs.jsonl`

