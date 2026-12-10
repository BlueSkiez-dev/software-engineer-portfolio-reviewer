# Evaluation framework

## The 16 dimensions

1. Professional positioning and personal branding
2. Portfolio information architecture, navigation, and usability
3. Visual design, responsiveness, and accessibility
4. Content quality, writing, and storytelling
5. Project selection, relevance, and technical diversity
6. Problem-solving ability and engineering judgement
7. Technical depth, architecture, and implementation quality
8. Code quality, maintainability, and best practices
9. Testing, reliability, security, and performance
10. Technical decision-making and trade-off explanations
11. Individual contribution, ownership, and collaboration
12. Business impact, measurable outcomes, and real-world usefulness
13. GitHub credibility, repository quality, and development practices
14. Professional consistency across portfolio, CV, LinkedIn, and GitHub
15. Recruiter-friendliness and ease of candidate evaluation
16. Role suitability and alignment with target engineering positions

## Scoring scale

Use a 0–5 scale for assessable dimensions: 0 = directly evidenced severe failure; 1 = substantially below expectations; 2 = material gaps; 3 = meets the level-appropriate bar; 4 = strong; 5 = exceptional, with concrete evidence. Do not assign 0 to missing evidence. Missing or inaccessible is `not_assessed`; outside role scope is `not_applicable` with a reason.

## Adaptive weights

Start from the role baseline below, then apply seniority modifiers from `seniority-rubrics.md`, renormalising only assessable dimensions. The weights are a transparent starting framework, not a universal labour-market standard. State the selected role, level, final weights, and confidence.

| Dimension | Frontend | Backend | Full-stack | Mobile | Generalist |
|---|---:|---:|---:|---:|---:|
| Positioning | 5 | 4 | 4 | 4 | 5 |
| IA/usability | 8 | 3 | 5 | 7 | 5 |
| Visual/responsive/accessibility | 10 | 2 | 5 | 8 | 5 |
| Content/storytelling | 6 | 5 | 5 | 5 | 6 |
| Project selection/diversity | 5 | 5 | 5 | 5 | 6 |
| Problem-solving/judgement | 7 | 9 | 8 | 8 | 8 |
| Technical depth/architecture | 9 | 11 | 10 | 10 | 9 |
| Code quality/maintainability | 8 | 9 | 8 | 8 | 8 |
| Testing/reliability/security/performance | 7 | 11 | 9 | 10 | 9 |
| Decisions/trade-offs | 7 | 8 | 8 | 8 | 7 |
| Ownership/collaboration | 5 | 6 | 6 | 6 | 5 |
| Impact/usefulness | 5 | 6 | 6 | 5 | 6 |
| GitHub/practices | 5 | 6 | 6 | 5 | 5 |
| Cross-asset consistency | 4 | 4 | 4 | 4 | 4 |
| Recruiter-friendliness | 4 | 3 | 3 | 3 | 4 |
| Role suitability | 5 | 8 | 8 | 8 | 8 |
| **Total** | **100** | **100** | **100** | **100** | **100** |

## Computing the score

For each assessable dimension, multiply `(score / 5)` by its active weight. The overall score is the weighted sum divided by the sum of active weights, multiplied by 100. Exclude `not_assessed` and `not_applicable` dimensions from numerator and denominator. Report evidence coverage as active weight assessed / total applicable weight. A score based on low coverage is provisional; a score without sufficient evidence should be withheld and replaced with a coverage summary.

The companion helper `scripts/score_report.py` implements deterministic validation and calculation. Do not change its input schema silently.

## Interpretation bands

- 90–100: Exceptional evidence for the target level; still validate in interviews.
- 80–89: Strong and credible portfolio; limited targeted improvements.
- 70–79: Competitive foundation; several gaps should be addressed.
- 60–69: Mixed evidence; meaningful improvements needed.
- 40–59: Significant gaps; portfolio does not yet make a convincing case.
- 0–39: Insufficient demonstrated evidence or severe issues in the assessable sample.

Never present these bands as empirically validated hiring probabilities. They are internal communication aids, not guarantees of interview or offer outcomes.
