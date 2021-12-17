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
    lines = [line.rstrip() for line in (text or "").replace("\r\n", "\n").splitlines()]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def compare_case_output(*, name: str, expected: str, actual: str, runtime_ms: int, time_limit_ms: int) -> CaseResult:
    if runtime_ms > time_limit_ms:
        return CaseResult(
            name=name,
            passed=False,
            runtime_ms=runtime_ms,
            diff_summary=f"Time limit exceeded ({runtime_ms}ms > {time_limit_ms}ms)",
        )
    exp_n = normalize_output(expected)
    act_n = normalize_output(actual)
    if exp_n == act_n:
        return CaseResult(name=name, passed=True, runtime_ms=runtime_ms)
    return CaseResult(
        name=name,
        passed=False,
        runtime_ms=runtime_ms,
        diff_summary=f"Expected {exp_n!r}, got {act_n!r}",
    )


def aggregate_lab_results(results: List[CaseResult]) -> dict:
    total = len(results)
    passed = sum(1 for r in results if r.passed)
    max_ms = max((r.runtime_ms for r in results), default=0)
    any_timeout = any("Time limit exceeded" in r.diff_summary for r in results)
    if total > 0 and passed == total:
        status = "passed"
    elif any_timeout:
        status = "timeout"
    else:
        status = "failed"
    return {
        "status": status,
        "passed_cases": passed,
        "total_cases": total,
        "max_runtime_ms": max_ms,
    }
