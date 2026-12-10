# Illustrative Sample Assessment

> **Fictional example.** Candidate, company, project, repository, metrics, and assessment details below are invented solely to demonstrate the report format. This is not a real hiring assessment or validated market benchmark.

## Review context

- Candidate: Jordan Lee (fictional)
- Target role: Mid-level Backend Engineer
- Target market: General international remote roles
- Materials: Portfolio homepage, one case study, public repository, API demo, and a sample CV
- Inspection: Website and repository read-only; no code was executed

## Executive assessment

The portfolio communicates a clear backend focus and provides one inspectable API project. The strongest evidence is a coherent service boundary, input validation, migration notes, and a small set of meaningful integration tests. The main weakness is that the case study describes reliability improvements without showing production telemetry or a reproducible before/after measurement. The reviewer should not treat this as proof that the reliability claim is false; it is currently candidate-reported.

## Illustrative scorecard

| Dimension | Weight | Score / 5 | Evidence status | Confidence |
|---|---:|---:|---|---|
| Positioning | 4% | 4 | Observed | High |
| Information architecture | 3% | 3 | Observed | Medium |
| Visual / accessibility | 2% | 3 | Partially observed | Low |
| Content / storytelling | 5% | 3 | Observed | Medium |
| Project selection | 5% | 3 | Observed | Medium |
| Problem-solving | 9% | 4 | Case-study rationale | Medium |
| Technical depth | 11% | 4 | Source and architecture | High |
| Code quality | 9% | 4 | Static source review | Medium |
| Testing / reliability / security / performance | 11% | 3 | Tests visible; not run | Medium |
| Decisions / trade-offs | 8% | 4 | Decision notes | Medium |
| Ownership / collaboration | 6% | 3 | Candidate-reported | Low |
| Business impact | 6% | Not assessed | Outcome not substantiated | — |
| GitHub credibility | 6% | 4 | Repository inspected | Medium |
| Professional consistency | 4% | 4 | CV and portfolio checked | Medium |
| Recruiter friendliness | 3% | 4 | Observed | Medium |
| Role suitability | 8% | 3 | Partial requirement evidence | Medium |

**Important:** A final numeric overall score is intentionally omitted in this teaching example. The row weights and scores are illustrative and are not a calculation fixture. A real assessment must use the scoring helper, exact selected weights, applicable-weight denominator, and disclosed evidence coverage.

## What works

1. The candidate's positioning quickly signals backend engineering.
2. The repository provides setup guidance, meaningful module boundaries, and examples of validation.
3. The case study explains one trade-off and why a simpler architecture was selected.

## What needs work

1. The claimed reliability outcome needs a source, measurement method, and timeframe—or should be described qualitatively without implying a measured improvement.
2. The README should document environment variables using safe placeholders and explain the local setup path.
3. The case study should distinguish what Jordan personally implemented from what the team owned.
4. Security posture cannot be certified by a brief static review; the report should list the specific checks actually performed.

## Priority roadmap

| Priority | Action | Acceptance criteria |
|---|---|---|
| P0 | Remove any real credentials from tracked files and rotate exposed secrets if any are found | No live secret remains in current files; any exposure is handled through provider revocation/rotation |
| P1 | Improve the case study's outcome evidence | Include a reproducible, attributable measurement or rewrite as an unmeasured qualitative outcome |
| P1 | Clarify ownership and collaboration | Identify individual responsibilities and team contributions accurately |
| P2 | Improve repository onboarding | A new reader can follow setup using documented prerequisites and safe sample configuration |

## Reviewer limitations

- No tests or builds were run.
- No production telemetry was accessed.
- Mobile responsiveness and keyboard navigation were not exhaustively tested.
- No claim is made about a hiring outcome.
