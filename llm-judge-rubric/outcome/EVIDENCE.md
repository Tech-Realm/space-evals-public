# Evidence: llm-judge-rubric

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check llm-judge-rubric`.

## Checks

```yaml
checks:
  - name: parse-recorded
    run: "python3 $LP_PACK_DIR/code/judge.py --cases $LP_PACK_DIR/outcome/fixtures/judge_cases.jsonl --rubric $LP_PACK_DIR/outcome/fixtures/rubric.txt --replies $LP_PACK_DIR/outcome/fixtures/replies.jsonl"
    expect_regex: "mean 3\\.00 over 3 \\(parse failures 0\\)"
  - name: live-judge-ranks
    description: "local llama3.2:3b judge must score the good answer above the wrong one"
    run: "python3 $LP_PACK_DIR/code/judge.py --cases $LP_PACK_DIR/outcome/fixtures/judge_cases.jsonl --rubric $LP_PACK_DIR/outcome/fixtures/rubric.txt --ollama llama3.2:3b | python3 -c \"import sys,re; d=dict(re.findall(r'^(\\w+) ([1-5])$', sys.stdin.read(), re.M)); print('RANKED' if int(d.get('good',0)) > int(d.get('wrong',9)) else 'WRONG ORDER', d)\""
    expect_stdout: "RANKED"
    timeout: 900
rubric:
  - "Output matches spec/SPEC.md Goal."
```

## Version 0.1.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:28:36 | ollama-judge | default | darwin-a8f040c2 | PASS | 8.85 |
| 2026-12-04T10:12:40 | ollama-judge | default | darwin-a8f040c2 | PASS | 31.74 |
| 2026-12-04T17:58:06 | ollama-judge | default | darwin-a8f040c2 | PASS | 41.9 |
| 2026-12-04T17:58:48 | ollama-judge | default | darwin-a8f040c2 | PASS | 41.59 |
| 2026-12-04T17:59:10 | ollama-judge | default | darwin-a8f040c2 | PASS | 21.96 |
| 2026-12-04T18:10:27 | ollama-judge | default | darwin-a8f040c2 | PASS | 79.22 |
| 2026-12-04T18:11:58 | ollama-judge | default | darwin-a8f040c2 | PASS | 91.61 |
| 2026-12-04T18:12:11 | ollama-judge | default | darwin-a8f040c2 | PASS | 12.8 |

## Inputs (fixtures)

- `outcome/fixtures/judge_cases.jsonl`
- `outcome/fixtures/replies.jsonl`
- `outcome/fixtures/rubric.txt`

