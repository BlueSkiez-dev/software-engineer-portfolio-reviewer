# Software Engineer Portfolio Reviewer

**A rigorous, evidence-driven AI reviewer for software engineering portfolios and technical credibility.**

Software Engineer Portfolio Reviewer helps engineers understand what their portfolio actually demonstrates to recruiters, hiring managers and technical reviewers. It evaluates professional presentation and engineering ability separately, inspects available technical evidence, adapts its standards to role and seniority, and turns findings into a prioritised improvement plan.

It is an open Agent Skill—not a hosted app. Compatible AI assistants use the instructions and references in this repository to guide a review. Browser, GitHub, terminal, sandbox and file-export capabilities depend on the host and its permissions.

## Start here

You do not need a complete portfolio or coding-agent setup to begin.

1. **[Install the skill](docs/INSTALLATION.md)** using the AI tool you already use.
2. **[Follow your first review walkthrough](docs/FIRST-REVIEW.md)** with any available portfolio or repository materials.
3. **[Copy a ready-made prompt](docs/PROMPTS.md)** for a quick review, comprehensive audit, deep technical inspection, job match or case-study critique.
4. **[Read a fictional sample assessment](docs/SAMPLE-REVIEW.md)** to see how evidence, scoring and limitations should be reported.
5. **[Check the FAQ](docs/FAQ.md)** and [troubleshooting guide](docs/TROUBLESHOOTING.md) for common questions.
6. **[Read the privacy guide](docs/PRIVACY.md)** before sharing source code, CVs or confidential work.

**[Download the latest release](https://github.com/BlueSkiez-dev/software-engineer-portfolio-reviewer/releases/latest)** · **[Browse the source](https://github.com/BlueSkiez-dev/software-engineer-portfolio-reviewer)**

## What it reviews

- Portfolio website, positioning, information architecture, navigation, responsiveness and accessibility.
- Project pages and engineering case studies: problem, constraints, role, ownership, architecture, decisions, trade-offs, implementation, validation and outcomes.
- GitHub profile and repositories: README quality, code organisation, dependency manifests, tests, CI configuration, commits and development practices.
- Live applications, demos, technical documentation, architecture diagrams and system walkthroughs.
- CV, LinkedIn, personal projects, open-source contributions and hackathon submissions.
- Technical credibility, maintainability, reliability, security, performance and role readiness where evidence is accessible.

## Who it supports

**Specialisations:** Frontend Engineers, Backend Engineers, Full-stack Engineers, Mobile App Developers, and Software Engineers (Generalist).

**Experience levels:** Students / Aspiring Developers, Internship Candidates, Entry-level / Junior, Mid-level, Senior, Staff / Principal, Lead Engineers / Engineering Managers, and career changers.

The skill is technology-agnostic. It adapts to the languages, frameworks, architecture and engineering context present in the submitted work. It does not reward technology fashion or penalise a candidate for not using a particular stack without a role-based reason.

## Review modes

| Mode | What it provides |
|---|---|
| **Quick Review** | First impression, strongest proof, biggest risks and highest-impact improvements |
| **Comprehensive Review** | Default 11-part assessment with 16-dimension scorecard, project review and hiring-readiness verdict |
| **Deep Technical Review** | Progressive repository, code, architecture, dependency, testing, security and reliability inspection |
| **Job Match Review** | Optional, separate comparison against a specific job description |

The reviewer begins with whatever the user provides. A complete intake is not required.

## How the assessment stays fair

The skill distinguishes:

- **Observed evidence:** directly inspected portfolio, source, documentation, tool output or demo behaviour.
- **Candidate-reported claims:** details supplied by the candidate but not independently verified.
- **Externally verified facts:** checked against authoritative sources and cited.
- **Engineering judgement:** the reviewer's reasoned interpretation of evidence.
- **Not Assessed:** information unavailable or insufficient for a responsible conclusion.
- **Not Applicable:** a criterion outside the role or project context, with explanation.

Missing evidence is not automatically a zero. A polished portfolio cannot compensate for weak technical proof, and a visually simple website cannot erase strong engineering work. The skill discloses role- and seniority-specific weights, evidence coverage and confidence. It can withhold the overall score when coverage is too low, and it flags demonstrated failures in role-critical requirements separately from the average.

The scoring framework is a transparent evaluation rubric, not an empirically calibrated hiring probability. A score cannot guarantee an interview or offer.

## Technical review and safety

The reviewer progresses from surface inspection to read-only static code inspection, then practical verification only when the user authorises it and an appropriately isolated environment is available. It never claims tests passed unless it actually ran them and observed the result.

It is read-only by default. It protects secrets, minimises personal data, treats repository code as untrusted, and asks explicitly before making code or file changes. Permission to edit does not grant permission to commit, push, deploy or modify external systems.

## Improve your portfolio

The skill supports three progressive paths:

1. **Assess:** identify problems, evidence, impact and recommended direction.
2. **Guide:** provide practical steps, examples, templates and acceptance criteria.
3. **Improve:** rewrite portfolio content or, after explicit permission, implement scoped code changes and validate them where safely supported.

See the [Engineering Case Study Guide](docs/ENGINEERING-CASE-STUDY-GUIDE.md) for a practical framework for communicating technical work.

## Example request

> Use Software Engineer Portfolio Reviewer for a comprehensive review of my portfolio: [URL]. I am targeting a Senior Backend Engineer role. Review the portfolio, GitHub repositories, live demos and case studies that you can access. Use the role- and seniority-specific scorecard, cite evidence for each important finding, distinguish claims from verified facts, disclose what you could not inspect, and give me a prioritised improvement roadmap. Do not invent metrics or claim to have run tests that you did not run.

More prompts are in [docs/PROMPTS.md](docs/PROMPTS.md).

## Repository contents

```text
software-engineer-portfolio-reviewer/
├── SKILL.md
├── agents/openai.yaml
├── references/       # Rubrics, evidence standards, privacy, research, technical inspection
├── templates/        # Quick, comprehensive, deep, job match, case-study and roadmap templates
├── docs/             # Installation, first review, prompts, FAQ, privacy, samples and guides
├── evals/            # Behavioural scenarios and quality rubric
├── scripts/          # Deterministic scoring and package validation
├── tests/            # Unit tests and synthetic fixtures
└── .github/          # Issue templates and automated release packaging
```

## Quality and contribution

Run the deterministic checks:

```bash
python scripts/validate_package.py
python -m unittest discover -s tests -v
python scripts/score_report.py tests/fixtures/sample_assessment.json
```

The [evaluation suite](evals/README.md) distinguishes deterministic software tests from behavioural review evaluations. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [the maintainer guide](docs/MAINTAINERS.md) before proposing rubric or release changes.

## Limitations

The review is only as comprehensive as the evidence and tools available to the host. Private repository access requires explicit authorisation. Live website and demo inspection require browser access. Practical code verification requires safe isolation and permission. Reports are assessments of submitted evidence, not guarantees of hiring outcomes.

## Version and licence

Current source version: **1.0.0** (expanded documentation and evaluation suite in progress). Versioned install ZIPs are published through [GitHub Releases](https://github.com/BlueSkiez-dev/software-engineer-portfolio-reviewer/releases). The project is licensed under [Apache-2.0](LICENSE).
