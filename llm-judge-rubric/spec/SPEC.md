# llm-judge-rubric

## Goal

Rubric scores for open-ended answers that agree with a human on the obvious cases.

## Steps

1. Write the rubric as 3-5 anchored levels.
2. Put question/answer pairs in a JSONL.
3. Run with a judge stronger than (and different from) the model under test.
4. Check 5-10 judged cases by hand; adjust the rubric wording, not the scores.

## Edge cases

- Judges prefer longer answers and the first option: keep length similar, swap A/B order for pairwise.
- Unparseable replies count as failures (exit 1), never as a default score.

## Don'ts

- Don't use the model under test as its own judge.
- Don't report judge scores without a human spot-check.
