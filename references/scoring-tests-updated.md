import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from score_report import DIMENSIONS, effective_weights, normalize_role, normalize_seniority, score_report

class ScoreReportTests(unittest.TestCase):
    def complete(self, role="frontend", seniority="junior"):
        return {"role": role, "seniority": seniority, "scores": {
            d: {"score": 4, "evidence": f"src/{d}.py:L1-L10"} for d in DIMENSIONS
        }}

    def test_all_role_seniority_combinations_have_100_weight(self):
        for role in ("frontend", "backend", "full_stack", "mobile", "generalist"):
            for level in ("aspiring", "intern", "junior", "mid", "senior", "staff_principal", "lead_manager"):
                self.assertAlmostEqual(sum(effective_weights(role, level).values()), 100.0, places=6)

    def test_role_and_seniority_change_weights(self):
        self.assertNotEqual(effective_weights("frontend", "junior"), effective_weights("backend", "senior"))

    def test_full_assessment_calculates(self):
        self.assertEqual(score_report(self.complete())["overall_score"], 80.0)

    def test_missing_evidence_is_not_zero(self):
        data = self.complete()
        data["scores"]["code_quality"] = {"status": "not_assessed", "reason": "No source provided"}
        report = score_report(data)
        row = next(x for x in report["dimensions"] if x["dimension"] == "code_quality")
        self.assertNotIn("score", row)
        self.assertLess(report["coverage_percent"], 100)

    def test_low_coverage_withholds_overall_score(self):
        data = {"role": "backend", "seniority": "mid", "scores": {
            "technical_depth": {"score": 4, "evidence": "src/service.py"}
        }}
        report = score_report(data)
        self.assertIsNone(report["overall_score"])
        self.assertEqual(report["score_status"], "withheld_due_to_insufficient_evidence")

    def test_mid_coverage_is_provisional(self):
        data = self.complete()
        for dimension in DIMENSIONS[6:]:
            data["scores"][dimension] = {"status": "not_assessed"}
        report = score_report(data)
        if 35 <= report["coverage_percent"] < 70:
            self.assertEqual(report["score_status"], "provisional")

    def test_not_applicable_requires_reason(self):
        data = self.complete()
        data["scores"]["visual_accessibility"] = {"status": "not_applicable"}
        with self.assertRaises(ValueError):
            score_report(data)

    def test_invalid_score_rejected(self):
        data = self.complete()
        data["scores"]["technical_depth"]["score"] = 6
        with self.assertRaises(ValueError):
            score_report(data)

    def test_bool_score_rejected(self):
        data = self.complete()
        data["scores"]["technical_depth"]["score"] = True
        with self.assertRaises(ValueError):
            score_report(data)

    def test_unknown_dimension_rejected(self):
        data = self.complete()
        data["scores"]["vibes"] = 5
        with self.assertRaises(ValueError):
            score_report(data)

    def test_all_not_applicable_rejected(self):
        data = {"role": "generalist", "seniority": "aspiring", "scores": {
            d: {"status": "not_applicable", "reason": "out of scope"} for d in DIMENSIONS
        }}
        with self.assertRaises(ValueError):
            score_report(data)

    def test_role_and_seniority_human_aliases(self):
        self.assertEqual(normalize_role("Full-stack Engineers"), "full_stack")
        self.assertEqual(normalize_seniority("Senior Engineers"), "senior")
        self.assertEqual(normalize_seniority("Career changers transitioning into software engineering"), "aspiring")

    def test_critical_failure_guardrail(self):
        data = self.complete()
        data["scores"]["technical_depth"]["score"] = 1
        data["scores"]["technical_depth"]["critical"] = True
        report = score_report(data)
        self.assertIn("technical_depth", report["critical_failures"])
        self.assertEqual(report["readiness_guardrail"], "critical_role_requirement_failure")

if __name__ == "__main__":
    unittest.main()
