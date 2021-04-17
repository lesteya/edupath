from datetime import date, timedelta
from typing import Iterable, List

from django.db.models import Count

from courses.models import Course, Enrollment, Lesson, LessonCompletion


def calculate_study_streak(activity_dates: Iterable[date], *, today: date) -> dict:
    unique_days = sorted({d for d in activity_dates if d <= today})
    if not unique_days:
        return {"current_streak": 0, "longest_streak": 0, "active_days": 0}

    longest = 1
    run = 1
    for i in range(1, len(unique_days)):
        if unique_days[i] == unique_days[i - 1] + timedelta(days=1):
            run += 1
            longest = max(longest, run)
        else:
            run = 1

    # Current streak counts if active today or yesterday
    current = 0
    cursor = today if unique_days[-1] == today else (today - timedelta(days=1))
    day_set = set(unique_days)
    while cursor in day_set:
        current += 1
        cursor -= timedelta(days=1)

    return {"current_streak": current, "longest_streak": longest, "active_days": len(unique_days)}
