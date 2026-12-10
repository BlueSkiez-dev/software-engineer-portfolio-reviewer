#!/usr/bin/env python3
"""Validate required Agent Skill files and local Markdown links."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
REQUIRED=['SKILL.md','README.md','LICENSE','references/evaluation-framework.md','references/evidence-and-confidence.md','references/improvement-protocol.md','references/job-match-and-market.md','references/research-foundation.md','references/review-workflow.md','references/security-and-privacy.md','references/seniority-rubrics.md','references/specialisation-rubrics.md','references/technical-inspection.md','templates/quick-review.md','templates/comprehensive-review.md','templates/deep-technical-review.md','templates/job-match-review.md','templates/improvement-roadmap.md','templates/project-case-study.md','scripts/score_report.py']
def validate():
 errors=[]
 for p in REQUIRED:
  if not (ROOT/p).is_file(): errors.append(f'Missing required file: {p}')
 skill=ROOT/'SKILL.md'
 if skill.exists():
  s=skill.read_text(encoding='utf-8')
  if not s.startswith('---\n'): errors.append('SKILL.md must start with YAML frontmatter')
  else:
   fm=s.split('---',2)[1]
   for key in ('name:','description:'):
    if key not in fm: errors.append(f'Frontmatter missing {key}')
   if 'name: software-engineer-portfolio-reviewer' not in fm: errors.append('Skill name does not match directory')
 for md in ROOT.rglob('*.md'):
  for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',md.read_text(encoding='utf-8')):
   if target.startswith(('http://','https://','mailto:','#')): continue
   rel=target.split('#',1)[0]
   if rel and not (md.parent/rel).exists(): errors.append(f'Broken link in {md.relative_to(ROOT)}: {target}')
 if errors:
  print('Validation failed:'); [print('-',e) for e in errors]; return 1
 print('Validation passed: required files and internal links are present (0 warnings)'); return 0
if __name__=='__main__': raise SystemExit(validate())
