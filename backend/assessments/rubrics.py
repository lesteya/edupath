"""Structured rubric evaluation and weighted score aggregation for lab assignments."""

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class RubricCriterion:
    key: str
    weight: float
    max_score: float


def evaluate_rubric(criteria: List[RubricCriterion], scores: Dict[str, float]) -> dict:
    if not criteria:
        return {"weighted_percent": 0.0, "passed": False, "breakdown": {}}

    total_weight = sum(c.weight for c in criteria)
    if total_weight <= 0:
        raise ValueError("Rubric criteria weights must sum to a positive number.")

    weighted_sum = 0.0
    breakdown = {}
    for c in criteria:
        raw = max(0.0, min(float(scores.get(c.key, 0.0)), c.max_score))
        ratio = raw / c.max_score if c.max_score > 0 else 0.0
        weighted_sum += ratio * c.weight
        breakdown[c.key] = round(ratio * 100.0, 1)

    pct = round((weighted_sum / total_weight) * 100.0, 2)
    return {"weighted_percent": pct, "passed": pct >= 70.0, "breakdown": breakdown}


def normalize_letter_grade(percent: float) -> str:
    if percent >= 90.0:
        return "A"
    if percent >= 80.0:
        return "B"
    if percent >= 70.0:
        return "C"
    if percent >= 60.0:
        return "D"
    return "F"
