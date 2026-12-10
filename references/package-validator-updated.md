#!/usr/bin/env python3
"""Validate the complete Agent Skill source tree and local Markdown links."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "SKILL.md", "README.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md",
    "agents/openai.yaml", "references/evaluation-framework.md",
    "references/evidence-and-confidence.md", "references/improvement-protocol.md",
    "references/job-match-and-market.md", "references/research-foundation.md",
    "references/review-workflow.md", "references/security-and-privacy.md",
    "references/seniority-rubrics.md", "references/specialisation-rubrics.md",
    "references/technical-inspection.md", "references/benchmark-library.md",
    "references/report-template.md", "references/scoring-framework.md",
    "templates/quick-review.md", "templates/comprehensive-review.md",
    "templates/deep-technical-review.md", "templates/job-match-review.md",
    "templates/improvement-roadmap.md", "templates/project-case-study.md",
    "docs/INSTALLATION.md", "docs/FIRST-REVIEW.md", "docs/PROMPTS.md",
    "docs/FAQ.md", "docs/PRIVACY.md", "docs/TROUBLESHOOTING.md",
    "docs/SAMPLE-REVIEW.md", "docs/ENGINEERING-CASE-STUDY-GUIDE.md",
    "docs/MAINTAINERS.md", "evals/README.md", "evals/TEST-CASES.md",
    "evals/SCORING-RUBRIC.md", "scripts/score_report.py",
]
def validate():
    errors = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")
    skill_path = ROOT / "SKILL.md"
    if skill_path.exists():
        skill = skill_path.read_text(encoding="utf-8")
        if not skill.startswith("---\n"):
            errors.append("SKILL.md must start with YAML frontmatter")
        else:
            frontmatter = skill.split("---", 2)[1]
            for required in ("name:", "description:", "license:"):
                if required not in frontmatter:
                    errors.append(f"SKILL.md frontmatter missing {required}")
            if "name: software-engineer-portfolio-reviewer" not in frontmatter:
                errors.append("Skill name does not match skill directory")
    for md in ROOT.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = target.split("#", 1)[0]
            if path and not (md.parent / path).exists():
                errors.append(f"Broken link in {md.relative_to(ROOT)}: {target}")
    workflow = ROOT / ".github/workflows/package-release.yml"
    if workflow.exists():
        body = workflow.read_text(encoding="utf-8")
        for marker in ("scripts/validate_package.py", "unittest discover", "sha256sum", "gh release upload"):
            if marker not in body:
                errors.append(f"Release workflow missing required step: {marker}")
    if errors:
        print("Validation failed:")
        for error in errors:
            print("-", error)
        return 1
    print(f"Validation passed: {len(REQUIRED)} required files, local Markdown links, and release workflow checks.")
    return 0
if __name__ == "__main__":
    raise SystemExit(validate())
