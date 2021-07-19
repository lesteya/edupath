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
