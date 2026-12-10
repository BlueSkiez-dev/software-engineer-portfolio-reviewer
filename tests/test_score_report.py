import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from score_report import DIMENSIONS,effective_weights,score_report
class Tests(unittest.TestCase):
 def full(self,role='frontend',seniority='junior'):
  return {'role':role,'seniority':seniority,'scores':{d:{'score':4,'evidence':'src/file.py:L1-L10'} for d in DIMENSIONS}}
 def test_weights_sum_to_100(self): self.assertAlmostEqual(sum(effective_weights('frontend','junior').values()),100,places=6)
 def test_role_and_level_change_weights(self): self.assertNotEqual(effective_weights('frontend','junior'),effective_weights('backend','senior'))
 def test_full_assessment(self): self.assertEqual(score_report(self.full())['overall_score'],80.0)
 def test_missing_is_not_zero(self):
  x=self.full(); x['scores']['code_quality']={'status':'not_assessed'}; r=score_report(x); self.assertNotIn('score',r['dimensions'][7])
 def test_low_coverage_withholds(self):
  x={'role':'backend','seniority':'mid','scores':{'technical_depth':{'score':4,'evidence':'src/service.py'}}}; self.assertIsNone(score_report(x)['overall_score'])
 def test_na_requires_reason(self):
  x=self.full(); x['scores']['visual_accessibility']={'status':'not_applicable'}
  with self.assertRaises(ValueError): score_report(x)
 def test_bad_score(self):
  x=self.full(); x['scores']['technical_depth']['score']=6
  with self.assertRaises(ValueError): score_report(x)
 def test_unknown_dimension(self):
  x=self.full(); x['scores']['vibes']=4
  with self.assertRaises(ValueError): score_report(x)
 def test_all_na_rejected(self):
  x={'role':'generalist','seniority':'aspiring','scores':{d:{'status':'not_applicable','reason':'n/a'} for d in DIMENSIONS}}
  with self.assertRaises(ValueError): score_report(x)
if __name__=='__main__': unittest.main()
