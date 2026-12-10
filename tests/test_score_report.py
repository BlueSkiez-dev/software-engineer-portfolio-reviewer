import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from score_report import DIMENSIONS,effective_weights,normalize_role,normalize_seniority,score_report
class ScoringTests(unittest.TestCase):
 def complete(self,role='frontend',level='junior'):
  return {'role':role,'seniority':level,'scores':{d:{'score':4,'evidence':f'src/{d}.py:L1-L9'} for d in DIMENSIONS}}
 def test_all_35_role_level_weights_sum_to_100(self):
  for r in ['frontend','backend','full_stack','mobile','generalist']:
   for l in ['aspiring','intern','junior','mid','senior','staff_principal','lead_manager']: self.assertAlmostEqual(sum(effective_weights(r,l).values()),100,places=6)
 def test_role_level_change_weights(self): self.assertNotEqual(effective_weights('frontend','junior'),effective_weights('backend','senior'))
 def test_full_score(self): self.assertEqual(score_report(self.complete())['overall_score'],80.0)
 def test_missing_not_zero(self):
  x=self.complete(); x['scores']['code_quality']={'status':'not_assessed'}; y=score_report(x); self.assertNotIn('score',next(a for a in y['dimensions'] if a['dimension']=='code_quality'))
 def test_low_coverage_withholds(self):
  x={'role':'backend','seniority':'mid','scores':{'technical_depth':{'score':4,'evidence':'src/service.py'}}}; self.assertIsNone(score_report(x)['overall_score'])
 def test_not_applicable_requires_reason(self):
  x=self.complete(); x['scores']['visual_accessibility']={'status':'not_applicable'}
  with self.assertRaises(ValueError): score_report(x)
 def test_invalid_score_rejected(self):
  x=self.complete(); x['scores']['technical_depth']['score']=6
  with self.assertRaises(ValueError): score_report(x)
 def test_bool_score_rejected(self):
  x=self.complete(); x['scores']['technical_depth']['score']=True
  with self.assertRaises(ValueError): score_report(x)
 def test_unknown_dimension_rejected(self):
  x=self.complete(); x['scores']['unknown']=3
  with self.assertRaises(ValueError): score_report(x)
 def test_critical_failure_flagged(self):
  x=self.complete(); x['scores']['technical_depth'].update(score=1,critical=True); self.assertEqual(score_report(x)['readiness_guardrail'],'critical_role_requirement_failure')
 def test_human_aliases(self):
  self.assertEqual(normalize_role('Full-stack Engineers'),'full_stack'); self.assertEqual(normalize_seniority('Senior Engineers'),'senior')
if __name__=='__main__': unittest.main()
