"""Drip-content release schedule and cohort pacing calculations."""

from datetime import date, timedelta
from typing import List


def generate_weekly_schedule(*, module_ids: List[int], start_date: date, days_per_module: int = 7) -> List[dict]:
    schedule = []
    for idx, mod_id in enumerate(module_ids):
        unlock = start_date + timedelta(days=idx * days_per_module)
        due = unlock + timedelta(days=days_per_module - 1)
        schedule.append({"module_id": mod_id, "unlock_date": unlock, "due_date": due})
    return schedule


def is_module_unlocked(*, unlock_date: date, today: date) -> bool:
    return today >= unlock_date


def evaluate_submission_timeliness(*, due_date: date, submitted_date: date, grace_days: int = 2) -> str:
    if submitted_date <= due_date:
        return "on_time"
    if submitted_date <= due_date + timedelta(days=grace_days):
        return "grace_period"
    return "late"


def remaining_seats(*, max_seats: int, enrolled_count: int) -> int:
    return max(0, max_seats - enrolled_count)
