#!/usr/bin/env python3
"""Deterministic evidence-aware portfolio scoring helper."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
DIMENSIONS=['positioning','information_architecture','visual_accessibility','content_storytelling','project_selection','problem_solving','technical_depth','code_quality','testing_reliability_security_performance','decisions_tradeoffs','ownership_collaboration','business_impact','github_credibility','professional_consistency','recruiter_friendliness','role_suitability']
ROLE_WEIGHTS={'frontend':[5,8,10,6,5,7,9,8,7,7,5,5,5,4,4,5],'backend':[4,3,2,5,5,9,11,9,11,8,6,6,6,4,3,8],'full_stack':[4,5,5,5,5,8,10,8,9,8,6,6,6,4,3,8],'mobile':[4,7,8,5,5,8,10,8,10,8,6,5,5,4,3,8],'generalist':[5,5,5,6,6,8,9,8,9,7,5,6,5,4,4,8]}
ROLE_ALIASES={'frontend engineer':'frontend','frontend engineers':'frontend','backend engineer':'backend','backend engineers':'backend','full-stack':'full_stack','full stack':'full_stack','full-stack engineer':'full_stack','full-stack engineers':'full_stack','mobile app developer':'mobile','mobile app developers':'mobile','mobile developer':'mobile','software engineer':'generalist','software engineer (generalist)':'generalist'}
LEVEL_ALIASES={'student':'aspiring','students':'aspiring','aspiring developer':'aspiring','students / aspiring developers':'aspiring','internship':'intern','internship candidate':'intern','internship candidates':'intern','entry-level':'junior','entry level':'junior','entry-level / junior engineers':'junior','junior engineer':'junior','mid-level':'mid','mid level':'mid','mid-level engineer':'mid','mid-level engineers':'mid','senior engineer':'senior','senior engineers':'senior','staff':'staff_principal','principal':'staff_principal','staff / principal':'staff_principal','staff / principal engineers':'staff_principal','lead engineer':'lead_manager','lead engineers / engineering managers':'lead_manager','engineering manager':'lead_manager','career changer':'aspiring','career changers transitioning into software engineering':'aspiring'}
MODS={'aspiring':[1,.9,.9,1,1,1.1,.9,1,.9,.9,.8,.8,.9,1,1,.9],'intern':[1,.9,.9,1,1,1.1,.9,1,1,.9,.9,.8,1,1,1,.9],'junior':[1,.9,.9,1,1,1,.95,1,1,.9,.9,.9,1,1,1,1],'mid':[1,1,1,1,1,1.05,1.05,1.05,1.05,1.05,1.05,1,1,1,1,1],'senior':[1,.95,.95,1,1,1.15,1.2,1.1,1.15,1.2,1.2,1.1,.95,1,.95,1.15],'staff_principal':[1,.9,.85,1,1,1.2,1.3,1.1,1.2,1.3,1.3,1.25,.9,1,.9,1.25],'lead_manager':[1,.9,.85,1,.95,1.2,1.15,1,1.1,1.25,1.35,1.2,.8,1,.9,1.2]}
def _norm(s): return ' '.join(str(s).strip().lower().replace('_',' ').split())
def normalize_role(v):
 k=_norm(v); return ROLE_ALIASES.get(k,k.replace(' ','_').replace('-','_'))
def normalize_seniority(v):
 k=_norm(v); return LEVEL_ALIASES.get(k,k.replace(' ','_').replace('-','_'))
def effective_weights(role,seniority):
 role=normalize_role(role); seniority=normalize_seniority(seniority)
 if role not in ROLE_WEIGHTS: raise ValueError(f'Unknown role: {role}')
 if seniority not in MODS: raise ValueError(f'Unknown seniority: {seniority}')
 raw=[a*b for a,b in zip(ROLE_WEIGHTS[role],MODS[seniority])]; total=sum(raw)
 return {k:v*100/total for k,v in zip(DIMENSIONS,raw)}
def score_report(data):
 role=normalize_role(data.get('role','generalist')); level=normalize_seniority(data.get('seniority','mid')); weights=effective_weights(role,level); scores=data.get('scores')
 if not isinstance(scores,dict): raise ValueError('scores must be an object keyed by known dimensions')
 extra=set(scores)-set(DIMENSIONS)
 if extra: raise ValueError('Unknown dimensions: '+', '.join(sorted(extra)))
 applicable=assessed=points=0.; rows=[]
 for d in DIMENSIONS:
  item=scores.get(d,{'status':'not_assessed'})
  if isinstance(item,(int,float)) and not isinstance(item,bool): item={'score':item,'status':'assessed'}
  if not isinstance(item,dict): raise ValueError(f'{d}: expected number or object')
  status=item.get('status','assessed' if 'score' in item else 'not_assessed'); w=weights[d]
  if status not in {'assessed','not_assessed','not_applicable'}: raise ValueError(f'Invalid status for {d}: {status}')
  if status=='not_applicable':
   if not item.get('reason'): raise ValueError(f'{d}: not_applicable requires a reason')
   rows.append({'dimension':d,'weight':round(w,2),'status':status,'reason':item['reason']}); continue
  applicable+=w
  if status=='not_assessed': rows.append({'dimension':d,'weight':round(w,2),'status':status,'reason':item.get('reason','No assessable evidence provided')}); continue
  s=item.get('score')
  if not isinstance(s,(int,float)) or isinstance(s,bool) or not 0<=s<=5: raise ValueError(f'{d}: score must be 0–5')
  if not item.get('evidence'): raise ValueError(f'{d}: assessed score requires an evidence anchor')
  assessed+=w; points+=(s/5)*w
  rows.append({'dimension':d,'weight':round(w,2),'status':status,'score':s,'confidence':item.get('confidence','medium'),'evidence':item['evidence'],'rationale':item.get('rationale',''),'critical':bool(item.get('critical',False))})
 if applicable<=0: raise ValueError('No applicable dimensions to score')
 coverage=assessed/applicable*100
 critical=[x['dimension'] for x in rows if x['status']=='assessed' and x.get('critical') and x.get('score',5)<=1]
 critical_unknown=[x['dimension'] for x in rows if x['status']=='not_assessed' and weights[x['dimension']]>=8]
 result={'role':role,'seniority':level,'weights':{k:round(v,2) for k,v in weights.items()},'coverage_percent':round(coverage,1),'assessed_weight':round(assessed,2),'applicable_weight':round(applicable,2),'dimensions':rows,'critical_failures':critical}
 if assessed==0 or coverage<35: result.update({'overall_score':None,'score_status':'withheld_due_to_insufficient_evidence'})
 else: result.update({'overall_score':round(points/assessed*100,1),'score_status':'provisional' if coverage<70 else 'scored'})
 result['readiness_guardrail']='critical_role_requirement_failure' if critical else ('critical_requirement_not_assessed' if critical_unknown else 'no_critical_guardrail_triggered')
 return result
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument('input'); p.add_argument('-o','--output'); a=p.parse_args(); data=json.loads(Path(a.input).read_text(encoding='utf-8')); result=json.dumps(score_report(data),indent=2)
 if a.output: Path(a.output).write_text(result+'\\n',encoding='utf-8')
 else: print(result)
 return 0
if __name__=='__main__':
 try: raise SystemExit(main())
 except (ValueError,json.JSONDecodeError,OSError) as e: print(f'Error: {e}',file=sys.stderr); raise SystemExit(2)
