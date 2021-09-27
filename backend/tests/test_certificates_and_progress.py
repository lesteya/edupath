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
