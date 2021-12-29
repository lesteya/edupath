import csv
import io
from datetime import date

import pytest

from cohorts.scheduling import (
    evaluate_submission_timeliness,
    generate_weekly_schedule,
    is_module_unlocked,
    remaining_seats,
)
from discussions.models import DiscussionThread, ThreadReply
from discussions.services import accept_reply, extract_mentions
from labs.evaluator import aggregate_lab_results, compare_case_output, normalize_output
from progress.reports import classify_learner_pace, export_roster_csv


def test_weekly_schedule_and_timeliness():
    sched = generate_weekly_schedule(module_ids=[10, 11, 12], start_date=date(2021, 9, 1), days_per_module=7)
    assert len(sched) == 3
    assert sched[0]["unlock_date"] == date(2021, 9, 1)
    assert sched[1]["unlock_date"] == date(2021, 9, 8)
    assert is_module_unlocked(unlock_date=date(2021, 9, 1), today=date(2021, 9, 2)) is True
    assert evaluate_submission_timeliness(due_date=date(2021, 9, 7), submitted_date=date(2021, 9, 7)) == "on_time"
    assert evaluate_submission_timeliness(due_date=date(2021, 9, 7), submitted_date=date(2021, 9, 9)) == "grace_period"
    assert evaluate_submission_timeliness(due_date=date(2021, 9, 7), submitted_date=date(2021, 9, 12)) == "late"
    assert remaining_seats(max_seats=40, enrolled_count=42) == 0


def test_lab_output_normalization_and_aggregation():
    assert normalize_output("42  \r\n\n") == "42"
    r1 = compare_case_output(name="basic", expected="10\n20", actual="10 \n20\n", runtime_ms=40, time_limit_ms=1000)
    r2 = compare_case_output(name="perf", expected="ok", actual="ok", runtime_ms=1500, time_limit_ms=1000)
    assert r1.passed is True
    assert r2.passed is False
    agg = aggregate_lab_results([r1, r2])
    assert agg["status"] == "timeout"
    assert agg["passed_cases"] == 1


@pytest.mark.django_db
def test_discussion_accept_reply_and_mentions(sample_course, instructor, student):
    lesson = sample_course.modules.first().lessons.first()
    thread = DiscussionThread.objects.create(lesson=lesson, author=student, title="Help with select_for_update", body="How?")
    reply = ThreadReply.objects.create(thread=thread, author=instructor, body="Hi @learner, wrap it in transaction.atomic.")
    assert extract_mentions(reply.body) == {"learner"}

    accept_reply(thread=thread, reply=reply, actor=student)
    thread.refresh_from_db()
    reply.refresh_from_db()
    assert thread.is_resolved is True
    assert reply.is_accepted_answer is True


def test_roster_export_and_pace_classification():
    raw = export_roster_csv(
        [{"username": "alice", "email": "a@example.com", "status": "active", "completed_lessons": 4, "total_lessons": 10, "progress_percent": 40.0}]
    )
    rows = list(csv.DictReader(io.StringIO(raw)))
    assert rows[0]["username"] == "alice"
    assert classify_learner_pace(actual_percent=50, expected_percent=50) == "on_track"
    assert classify_learner_pace(actual_percent=35, expected_percent=50) == "slightly_behind"
    assert classify_learner_pace(actual_percent=10, expected_percent=50) == "at_risk"
