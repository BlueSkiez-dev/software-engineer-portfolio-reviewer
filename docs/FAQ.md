# Frequently Asked Questions

## What is this project?

Software Engineer Portfolio Reviewer is an open Agent Skill: a reusable set of instructions and supporting references that helps a compatible AI assistant review software engineering portfolios. It is not a hosted assessment service or a guarantee of employment.

## Do I need to provide every asset?

No. Start with whatever you have: a portfolio URL, GitHub profile, repository, live demo, CV, LinkedIn profile, case study, screenshots, architecture diagram, or job description. The reviewer must begin with available evidence and identify what it could not access.

## Which engineering roles are supported?

Frontend, backend, full-stack, mobile application, and generalist software engineers. The skill adapts to technologies and frameworks rather than requiring one fixed stack.

## Which experience levels are supported?

Students and aspiring developers, internship candidates, junior, mid-level, senior, Staff/Principal, lead engineers and engineering managers, and career changers.

## Does the reviewer run my code?

Not by default. It starts with surface and read-only static inspection. Practical verification is allowed only when the user has authorised it and the environment is appropriately isolated. If those conditions are unavailable, the report must say that the review was static-only.

## Can it inspect private repositories?

Only if the AI tool has authorised access. Never share credentials or personal access tokens in chat to enable access. If a repository is private or inaccessible, supply approved excerpts, redacted files, or a sanitized archive instead.

## What does Not Assessed mean?

The reviewer did not have enough evidence to evaluate a dimension. It is not a zero and does not imply the candidate lacks the skill. Evidence coverage must be disclosed.

## How is the score calculated?

The score uses a 0–5 rating for each assessable dimension, weighted by role and seniority. The weights are disclosed. Missing criteria are excluded from the score denominator; low evidence coverage can cause the total score to be withheld. The weights are a transparent rubric, not an empirically validated hiring probability.

## Can a high score hide a critical weakness?

It must not. The report separately flags critical weaknesses in role-essential competencies. A strong overall average cannot cancel a demonstrated failure in a mandatory requirement, nor should a missing piece of evidence be treated as a demonstrated failure.

## Does a review guarantee an interview or offer?

No. It assesses the available portfolio evidence. Hiring decisions also depend on interviews, business needs, experience, collaboration, and the employer's process.

## Can it review a job description?

Yes. Job Match Review is a separate optional mode. It compares vacancy requirements with the candidate's evidence and keeps that result separate from the general portfolio score.

## Will it rewrite my portfolio or code?

It can assess, guide, and rewrite portfolio content when requested. For actual code or file changes it must explain the problem, recommend a solution, and explicitly ask: “Would you like me to implement this fix?” It must wait for approval before implementing.

## What about confidential work?

Do not upload information you are not authorised to disclose. Redact personal data, customer information, credentials, unreleased details, and secrets. Read the [Privacy and Security Guide](PRIVACY.md).

## Does a GitHub green contribution graph prove engineering ability?

No. Commit count, stars, contribution streaks, language percentages, and repository count are weak signals by themselves. The reviewer should inspect meaningful implementation, tests, documentation, design decisions, ownership, and outcomes.

## What can the skill actually access?

It depends on the host. Website inspection requires browser access. Private GitHub inspection requires authorised repository access. Local code execution requires terminal access and an appropriate isolated environment. Markdown export requires file-creation capability. The skill must never claim a capability the host does not provide.

## How do I update the skill?

Use the latest versioned release ZIP or update the folder through your supported skills installer. Keep personal modifications separately before replacing an installation.
