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
