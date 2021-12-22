"""Instructor CSV roster report and pacing export."""

import csv
import io
from typing import List


def export_roster_csv(rows: List[dict]) -> str:
    fieldnames = ["username", "email", "status", "completed_lessons", "total_lessons", "progress_percent"]
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames)
    writer.writeheader()
    for row in rows:
        writer.writerow({k: row.get(k, "") for k in fieldnames})
    return buf.getvalue()


def classify_learner_pace(*, actual_percent: float, expected_percent: float) -> str:
    delta = actual_percent - expected_percent
    if delta >= -5.0:
        return "on_track"
    if delta >= -25.0:
        return "slightly_behind"
    return "at_risk"
