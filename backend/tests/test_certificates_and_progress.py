from datetime import date, timedelta

import pytest

from certificates.generator import check_certificate_eligibility, compute_certificate_hash, issue_certificate
from courses.services import CourseService
from live.presence import join_room, leave_room, list_room_members
from progress.analytics import calculate_study_streak, get_course_funnel


def test_study_streak_tracks_current_and_longest():
    today = date(2021, 9, 20)
    dates = [
        date(2021, 9, 10),
        date(2021, 9, 11),
        date(2021, 9, 12),
        date(2021, 9, 13),
        date(2021, 9, 19),
        date(2021, 9, 20),
    ]
    res = calculate_study_streak(dates, today=today)
    assert res["longest_streak"] == 4
    assert res["current_streak"] == 2
    assert res["active_days"] == 6


def test_study_streak_handles_empty_activity():
    assert calculate_study_streak([], today=date(2021, 9, 20))["current_streak"] == 0


@pytest.mark.django_db
def test_certificate_issuance_requires_completed_lessons(student, sample_course):
    enrollment = CourseService.enroll_student(student=student, course=sample_course)
    assert check_certificate_eligibility(enrollment)["eligible"] is False

    for lesson in sample_course.modules.first().lessons.all():
        CourseService.mark_lesson_complete(enrollment=enrollment, lesson=lesson)

    cert = issue_certificate(enrollment)
    expected = compute_certificate_hash(
        serial_number=cert.serial_number,
        student_id=student.id,
        course_slug=sample_course.slug,
    )
    assert cert.verification_hash == expected


@pytest.mark.django_db
def test_course_funnel_computes_completion_rates(student, sample_course):
    enrollment = CourseService.enroll_student(student=student, course=sample_course)
    first_lesson = sample_course.modules.first().lessons.order_by("position").first()
    CourseService.mark_lesson_complete(enrollment=enrollment, lesson=first_lesson)
    funnel = get_course_funnel(sample_course)
    assert funnel[0]["completion_rate_pct"] == 100.0
    assert funnel[1]["completion_rate_pct"] == 0.0


def test_presence_join_and_leave_room():
    join_room("django-internals", "alice")
    join_room("django-internals", "bob")
    assert list_room_members("django-internals") == ["alice", "bob"]
    leave_room("django-internals", "alice")
    assert list_room_members("django-internals") == ["bob"]
