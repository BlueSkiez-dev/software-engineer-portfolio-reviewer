#!/usr/bin/env python3
"""Validate required Agent Skill package files and local Markdown links."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
REQUIRED=['SKILL.md','README.md','LICENSE','CHANGELOG.md','CONTRIBUTING.md','agents/openai.yaml','references/evaluation-framework.md','references/evidence-and-confidence.md','references/improvement-protocol.md','references/job-match-and-market.md','references/research-foundation.md','references/review-workflow.md','references/security-and-privacy.md','references/seniority-rubrics.md','references/specialisation-rubrics.md','references/technical-inspection.md','references/benchmark-library.md','references/report-template.md','references/scoring-framework.md','templates/quick-review.md','templates/comprehensive-review.md','templates/deep-technical-review.md','templates/job-match-review.md','templates/improvement-roadmap.md','templates/project-case-study.md','docs/INSTALLATION.md','docs/FIRST-REVIEW.md','docs/PROMPTS.md','docs/FAQ.md','docs/PRIVACY.md','docs/TROUBLESHOOTING.md','docs/SAMPLE-REVIEW.md','docs/ENGINEERING-CASE-STUDY-GUIDE.md','docs/MAINTAINERS.md','evals/README.md','evals/TEST-CASES.md','evals/SCORING-RUBRIC.md','scripts/score_report.py']
def validate():
 errors=[]
 for rel in REQUIRED:
  if not (ROOT/rel).is_file(): errors.append(f'Missing required file: {rel}')
 sp=ROOT/'SKILL.md'
 if sp.exists():
  s=sp.read_text(encoding='utf-8')
  if not s.startswith('---\\n'): errors.append('SKILL.md must start with YAML frontmatter')
  else:
   fm=s.split('---',2)[1]
   for key in ('name:','description:','license:'):
    if key not in fm: errors.append(f'Frontmatter missing {key}')
   if 'name: software-engineer-portfolio-reviewer' not in fm: errors.append('Skill name does not match directory')
 for md in ROOT.rglob('*.md'):
  for target in re.findall(r'\\[[^\\]]+\\]\\(([^)]+)\\)',md.read_text(encoding='utf-8')):
   if target.startswith(('http://','https://','mailto:','#')): continue
   rel=target.split('#',1)[0]
   if rel and not (md.parent/rel).exists(): errors.append(f'Broken link in {md.relative_to(ROOT)}: {target}')
 if errors:
  print('Validation failed:'); [print('-',e) for e in errors]; return 1
 print(f'Validation passed: {len(REQUIRED)} required files and local Markdown links.'); return 0
if __name__=='__main__': raise SystemExit(validate())
