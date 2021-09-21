"""Output comparison and resource-budget checks for coding lab evaluations."""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class CaseResult:
    name: str
    passed: bool
    runtime_ms: int
    diff_summary: str = ""
