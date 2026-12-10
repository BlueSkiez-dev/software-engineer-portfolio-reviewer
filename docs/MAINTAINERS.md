# Maintainer Guide

## Project layers

- `SKILL.md`: concise operating instructions and task routing.
- `references/`: detailed evaluation methodology and security constraints.
- `templates/`: reusable report and case-study structures.
- `docs/`: user-facing installation, first-run, prompts, privacy, examples and troubleshooting.
- `evals/`: behavioural regression prompts and quality rubric.
- `scripts/`: deterministic validation and score calculation.
- `.github/workflows/`: automated validation and release packaging.

## Change management

When changing any rubric or workflow, update the relevant reference, `SKILL.md` routing if needed, a user-facing explanation if behaviour changes, and at least one regression scenario. Weight changes must be validated across every role/seniority combination and should not be described as empirically calibrated unless that evidence exists.

## Release process

1. Update `CHANGELOG.md` and release notes.
2. Update the skill version metadata in `SKILL.md` if appropriate.
3. Run package validation, unit tests, and sample fixture scoring locally.
4. Review the clean package file list: only `SKILL.md` and necessary references belong in the install bundle.
5. Push a semantic version tag such as `v1.1.0`, or run the `Package and publish skill release` workflow manually with the tag and notes file.
6. Confirm the workflow passed and inspect the ZIP contents and SHA-256 checksum attached to the GitHub Release.
7. Update README current-version and release links when a new release is published.

## Release safety

The workflow must run validation before packaging. Do not publish if deterministic tests fail. Avoid embedding test fixtures, docs, evaluation cases, credentials or repository metadata in the install ZIP. Preserve the full source repository independently.

## Behavioural evaluations

Use fictional candidate profiles and synthetic repositories. Record host, model, date, skill tag/commit, permissions and actual result. A unit test passing does not prove the language model follows every instruction; behavioural evaluations are a separate quality measure.
