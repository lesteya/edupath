"""Structured rubric evaluation and weighted score aggregation for lab assignments."""

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class RubricCriterion:
    key: str
    weight: float
    max_score: float
