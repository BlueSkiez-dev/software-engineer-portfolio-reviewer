# Contributing

Thank you for helping improve Software Engineer Portfolio Reviewer.

## What makes a useful contribution?

- Clearer installation, first-use, troubleshooting, or platform guidance.
- More accurate specialisation and seniority rubrics.
- Better scoring calibration, evidence coverage, or confidence handling.
- Technical inspection guidance grounded in official documentation and safe practice.
- New synthetic evaluation scenarios and sample assessments.
- More useful report templates, prompts, or engineering case-study guidance.
- Bug reports showing fabricated evidence, inconsistent scoring, unsafe execution, or unapproved modifications.

## Non-negotiable principles

1. Evidence before judgement; never fabricate metrics, ownership, test outcomes, or sources.
2. Missing evidence is not automatically failure or zero.
3. Keep role and seniority calibration explicit.
4. Do not reward popularity, commit count, technology fashion, or project volume without substance.
5. Preserve read-only defaults, secret protection, safe execution, and explicit permission gates.
6. Do not make hiring guarantees or use sensitive personal traits in assessments.
7. Keep the core skill portable; platform-specific instructions belong in adapters or documentation.

## Development checks

```bash
python scripts/validate_package.py
python -m unittest discover -s tests -v
python scripts/score_report.py tests/fixtures/sample_assessment.json
```

All checks must pass before proposing a release. Update tests when changing scoring or safety behaviour. Behavioural evaluation cases are in `evals/`.

## Pull requests

Explain the problem, intended behaviour, affected roles/levels, compatibility impact, and validation performed. For weighting changes, show all role/level totals and explain the rationale. For technical security guidance, cite an authoritative source and date checked.

## Evaluation fixtures

Use fictional names, synthetic repositories, and fake secrets only. Never add a real candidate's CV, portfolio, credentials, private repository content, or confidential work to tests.
