# Evidence: regression-gate-before-ship

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check regression-gate-before-ship`.

## Checks

```yaml
checks:
  - name: ships-better
    run: "python3 $LP_PACK_DIR/code/gate.py $LP_PACK_DIR/outcome/fixtures/base.json $LP_PACK_DIR/outcome/fixtures/better.json --no-new-fails"
    expect_stdout: "SHIP"
  - name: blocks-worse
    run: "python3 $LP_PACK_DIR/code/gate.py $LP_PACK_DIR/outcome/fixtures/base.json $LP_PACK_DIR/outcome/fixtures/worse.json"
    expect_exit: 1
rubric:
  - "Output matches spec/SPEC.md Goal."
```

## Version 0.1.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:28:37 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.31 |
| 2026-12-04T10:12:28 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:57:30 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T17:57:30 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T17:57:30 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:09:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T18:09:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:09:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |

## Inputs (fixtures)

- `outcome/fixtures/base.json`
- `outcome/fixtures/better.json`
- `outcome/fixtures/worse.json`

