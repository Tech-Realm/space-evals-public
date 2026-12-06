<!-- lp:generated:start -->
# Evals (public packs): pack index

Space `evals-public` · category ai-training · visibility public-approved · owner waleed

## ai-training

### eval-on-fixture 0.1.0

Score any model on a fixed case set (exact, contains, regex, JSON keys, numeric) from recorded outputs, local Ollama or any command; prints a score and fails below a threshold.

Goal: A repeatable score for a model on a fixed case set, with per-case PASS/FAIL and a JSON report.

- path: `eval-on-fixture/`
- keys: OPENROUTER_API_KEY
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 3/3 via ollama-local · reliability 8/8

### llm-judge-rubric 0.1.0

Grade open-ended answers 1-5 against a written rubric with an LLM judge (local Ollama first), strict SCORE/REASON parsing and a minimum-mean gate.

Goal: Rubric scores for open-ended answers that agree with a human on the obvious cases.

- path: `llm-judge-rubric/`
- keys: OPENROUTER_API_KEY
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via ollama-judge · reliability 8/8

### regression-gate-before-ship 0.1.0

Block a model swap when the candidate scores worse than the current model on the same eval set (max drop, or any newly failing case).

Goal: A ship/block decision for a candidate model based on the same eval set as the current model.

- path: `regression-gate-before-ship/`
- keys: none
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via python-stdlib · reliability 8/8
<!-- lp:generated:end -->
