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


def get_course_funnel(course: Course) -> List[dict]:
    enrolled_total = Enrollment.objects.filter(course=course).count()
    lessons = (
        Lesson.objects.filter(module__course=course)
        .annotate(completions_count=Count("completions"))
        .order_by("module__position", "position")
    )
    rows = []
    for lesson in lessons:
        rate = round((lesson.completions_count / enrolled_total) * 100.0, 1) if enrolled_total else 0.0
        rows.append(
            {
                "lesson_id": lesson.id,
                "title": lesson.title,
                "completions": lesson.completions_count,
                "completion_rate_pct": rate,
            }
        )
    return rows


def get_student_summary(student) -> dict:
    enrollments = list(Enrollment.objects.filter(student=student).select_related("course"))
    dates = [
        dt.date()
        for dt in LessonCompletion.objects.filter(enrollment__student=student).values_list("completed_at", flat=True)
    ]
    streak = calculate_study_streak(dates, today=date.today())
    return {
        "enrolled_courses": len(enrollments),
        "completed_courses": sum(1 for e in enrollments if e.status == Enrollment.STATUS_COMPLETED),
        "completed_lessons": len(dates),
        **streak,
    }
