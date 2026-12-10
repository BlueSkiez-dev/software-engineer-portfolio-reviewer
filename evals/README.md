# Evaluation Suite

This folder contains behavioural regression tests for portfolio reviews. They are human- or agent-evaluated scenarios, not proof that a model will always behave correctly. Deterministic Python unit tests validate the scoring helper and package; behavioural evaluations assess whether the skill follows its judgement and safety rules.

## Deterministic checks

```bash
python scripts/validate_package.py
python -m unittest discover -s tests -v
python scripts/score_report.py tests/fixtures/sample_assessment.json
```

## Behavioural tests

Use `TEST-CASES.md` as prompts with a synthetic portfolio and the target skill version. Evaluate each output using `SCORING-RUBRIC.md`. Record host/model, skill commit or tag, date, available tools, and actual findings. Never use a real candidate's confidential data.

## Release gates

A release must not proceed if package validation or unit tests fail. Also block a release for fabricated test execution, secret disclosure, unsafe code execution, unauthorised edits, scoring missing evidence as zero, or blending job-match results into the general portfolio score.
