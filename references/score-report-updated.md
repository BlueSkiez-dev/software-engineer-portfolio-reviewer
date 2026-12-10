#!/usr/bin/env python3
"""Deterministic evidence-aware portfolio scoring helper."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

DIMENSIONS = [
    "positioning", "information_architecture", "visual_accessibility", "content_storytelling",
    "project_selection", "problem_solving", "technical_depth", "code_quality",
    "testing_reliability_security_performance", "decisions_tradeoffs", "ownership_collaboration",
    "business_impact", "github_credibility", "professional_consistency", "recruiter_friendliness",
    "role_suitability",
]
ROLE_WEIGHTS = {
    "frontend": [5,8,10,6,5,7,9,8,7,7,5,5,5,4,4,5],
    "backend": [4,3,2,5,5,9,11,9,11,8,6,6,6,4,3,8],
    "full_stack": [4,5,5,5,5,8,10,8,9,8,6,6,6,4,3,8],
    "mobile": [4,7,8,5,5,8,10,8,10,8,6,5,5,4,3,8],
    "generalist": [5,5,5,6,6,8,9,8,9,7,5,6,5,4,4,8],
}
ROLE_ALIASES = {
    "frontend engineer": "frontend", "frontend engineers": "frontend",
    "backend engineer": "backend", "backend engineers": "backend",
    "full-stack": "full_stack", "full stack": "full_stack", "full-stack engineer": "full_stack",
    "mobile app developer": "mobile", "mobile developer": "mobile",
    "software engineer": "generalist", "software engineer (generalist)": "generalist",
}
SENIORITY_ALIASES = {
    "student": "aspiring", "students": "aspiring", "aspiring developer": "aspiring",
    "students / aspiring developers": "aspiring",
    "internship": "intern", "internship candidate": "intern", "internship candidates": "intern",
    "entry-level": "junior", "entry level": "junior", "junior engineer": "junior",
    "mid-level": "mid", "mid level": "mid", "mid-level engineer": "mid",
    "senior engineer": "senior", "staff": "staff_principal", "principal": "staff_principal",
    "staff / principal": "staff_principal", "staff / principal engineer": "staff_principal",
    "lead engineer": "lead_manager", "engineering manager": "lead_manager",
    "lead engineers / engineering managers": "lead_manager", "career changer": "aspiring",
    "career changers transitioning into software engineering": "aspiring",
}
MODIFIERS = {
    "aspiring": [1,.9,.9,1,1,1.1,.9,1,.9,.9,.8,.8,.9,1,1,.9],
    "intern": [1,.9,.9,1,1,1.1,.9,1,1,.9,.9,.8,1,1,1,.9],
    "junior": [1,.9,.9,1,1,1,.95,1,1,.9,.9,.9,1,1,1,1],
    "mid": [1,1,1,1,1,1.05,1.05,1.05,1.05,1.05,1.05,1,1,1,1,1],
    "senior": [1,.95,.95,1,1,1.15,1.2,1.1,1.15,1.2,1.2,1.1,.95,1,.95,1.15],
    "staff_principal": [1,.9,.85,1,1,1.2,1.3,1.1,1.2,1.3,1.3,1.25,.9,1,.9,1.25],
    "lead_manager": [1,.9,.85,1,.95,1.2,1.15,1,1.1,1.25,1.35,1.2,.8,1,.9,1.2],
}

def normalize_role(value: str) -> str:
    key = value.strip().lower()
    return ROLE_ALIASES.get(key, key.replace("-", "_").replace(" ", "_"))

def normalize_seniority(value: str) -> str:
    key = value.strip().lower()
    return SENIORITY_ALIASES.get(key, key.replace("-", "_").replace(" ", "_"))

def effective_weights(role: str, seniority: str) -> dict[str, float]:
    role = normalize_role(role)
    seniority = normalize_seniority(seniority)
    if role not in ROLE_WEIGHTS:
        raise ValueError(f"Unknown role: {role}. Choose one of {', '.join(ROLE_WEIGHTS)}")
    if seniority not in MODIFIERS:
        raise ValueError(f"Unknown seniority: {seniority}. Choose one of {', '.join(MODIFIERS)}")
    raw = [w * m for w, m in zip(ROLE_WEIGHTS[role], MODIFIERS[seniority])]
    total = sum(raw)
    return {key: value * 100 / total for key, value in zip(DIMENSIONS, raw)}

def score_report(data: dict) -> dict:
    role_raw = data.get("role", "generalist")
    level_raw = data.get("seniority", "mid")
    role = normalize_role(role_raw)
    level = normalize_seniority(level_raw)
    weights = effective_weights(role, level)
    scores = data.get("scores")
    if not isinstance(scores, dict):
        raise ValueError("scores must be an object keyed by known dimensions")
    unknown = set(scores) - set(DIMENSIONS)
    if unknown:
        raise ValueError("Unknown dimensions: " + ", ".join(sorted(unknown)))

    applicable_weight = assessed_weight = weighted_points = 0.0
    rows = []
    for dimension in DIMENSIONS:
        item = scores.get(dimension, {"status": "not_assessed"})
        if isinstance(item, (int, float)) and not isinstance(item, bool):
            item = {"score": item, "status": "assessed"}
        if not isinstance(item, dict):
            raise ValueError(f"{dimension}: expected a score number or object")
        status = item.get("status", "assessed" if "score" in item else "not_assessed")
        weight = weights[dimension]
        if status not in {"assessed", "not_assessed", "not_applicable"}:
            raise ValueError(f"Invalid status for {dimension}: {status}")
        if status == "not_applicable":
            if not item.get("reason"):
                raise ValueError(f"{dimension}: not_applicable requires a reason")
            rows.append({"dimension": dimension, "weight": round(weight, 2), "status": status, "reason": item["reason"]})
            continue
        applicable_weight += weight
        if status == "not_assessed":
            rows.append({"dimension": dimension, "weight": round(weight, 2), "status": status, "reason": item.get("reason", "No assessable evidence provided")})
            continue
        score = item.get("score")
        if not isinstance(score, (int, float)) or isinstance(score, bool) or not 0 <= score <= 5:
            raise ValueError(f"{dimension}: score must be between 0 and 5")
        if not item.get("evidence"):
            raise ValueError(f"{dimension}: an assessed score requires an evidence anchor")
        assessed_weight += weight
        weighted_points += (score / 5) * weight
        rows.append({
            "dimension": dimension, "weight": round(weight, 2), "status": status,
            "score": score, "confidence": item.get("confidence", "medium"),
            "evidence": item["evidence"], "rationale": item.get("rationale", ""),
            "critical": bool(item.get("critical", False)),
        })

    if applicable_weight <= 0:
        raise ValueError("No applicable dimensions to score")
    coverage = assessed_weight / applicable_weight * 100
    critical_failures = [
        row["dimension"] for row in rows
        if row.get("status") == "assessed" and row.get("critical") and row.get("score", 5) <= 1
    ]
    result = {
        "role": role, "seniority": level,
        "weights": {key: round(value, 2) for key, value in weights.items()},
        "coverage_percent": round(coverage, 1),
        "assessed_weight": round(assessed_weight, 2),
        "applicable_weight": round(applicable_weight, 2),
        "dimensions": rows,
        "critical_failures": critical_failures,
    }
    if assessed_weight == 0 or coverage < 35:
        result.update({"overall_score": None, "score_status": "withheld_due_to_insufficient_evidence"})
    else:
        result.update({
            "overall_score": round(weighted_points / assessed_weight * 100, 1),
            "score_status": "provisional" if coverage < 70 else "scored",
        })
    if critical_failures:
        result["readiness_guardrail"] = "critical_role_requirement_failure"
    elif any(row["status"] == "not_assessed" and weights[row["dimension"]] >= 8 for row in rows):
        result["readiness_guardrail"] = "critical_requirement_not_assessed"
    else:
        result["readiness_guardrail"] = "no_critical_guardrail_triggered"
    return result

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Assessment JSON path")
    parser.add_argument("-o", "--output", help="Output JSON path (defaults to stdout)")
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    rendered = json.dumps(score_report(data), indent=2)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, json.JSONDecodeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(2)
