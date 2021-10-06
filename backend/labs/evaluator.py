"""Output comparison and resource-budget checks for coding lab evaluations."""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class CaseResult:
    name: str
    passed: bool
    runtime_ms: int
    diff_summary: str = ""


def normalize_output(text: str) -> str:
    lines = [line.rstrip() for line in (text or "").splitlines()]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)
