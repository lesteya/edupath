"""Weekly learner study digest & upcoming cohort deadline reminders."""

from datetime import date, timedelta
from typing import List


def filter_upcoming_deadlines(releases: List[dict], *, today: date, horizon_days: int = 7) -> List[dict]:
    cutoff = today + timedelta(days=horizon_days)
    upcoming = [
        r for r in releases
        if r.get("due_date") is not None and today <= r["due_date"] <= cutoff
    ]
    return sorted(upcoming, key=lambda r: r["due_date"])
