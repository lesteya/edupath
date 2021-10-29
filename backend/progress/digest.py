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


def render_weekly_digest(*, username: str, lessons_this_week: int, current_streak: int, upcoming: List[dict]) -> str:
    lines = [
        f"Hi {username},",
        f"You completed {lessons_this_week} lesson(s) this week (current streak: {current_streak}d).",
    ]
    if upcoming:
        lines.append("Upcoming deadlines:")
        for item in upcoming:
            lines.append(f"- {item['module_title']}: due {item['due_date'].isoformat()}")
    else:
        lines.append("No upcoming module deadlines in the next 7 days.")
    return "\n".join(lines)
