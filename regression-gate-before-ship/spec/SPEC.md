# regression-gate-before-ship

## Goal

A ship/block decision for a candidate model based on the same eval set as the current model.

## Steps

1. Run eval-on-fixture for the current model with --report base.json.
2. Same for the candidate with --report candidate.json.
3. `python3 code/gate.py base.json candidate.json --max-drop 0.02 --no-new-fails`.
4. SHIP: swap the model; BLOCK: read the newly failed cases.

## Edge cases

- Small case sets are noisy: one case is 25% of a 4-case set; use 50+ cases for real decisions.

## Don'ts

- Don't override a BLOCK without reading the failed cases.
