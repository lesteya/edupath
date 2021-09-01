from datetime import date

from progress.digest import filter_upcoming_deadlines, render_weekly_digest


def test_filter_upcoming_deadlines_sorts_within_horizon():
    today = date(2021, 10, 1)
    releases = [
        {"module_title": "Past", "due_date": date(2021, 9, 28)},
        {"module_title": "Later", "due_date": date(2021, 10, 15)},
        {"module_title": "Second", "due_date": date(2021, 10, 6)},
        {"module_title": "First", "due_date": date(2021, 10, 3)},
    ]
    res = filter_upcoming_deadlines(releases, today=today, horizon_days=7)
    assert [r["module_title"] for r in res] == ["First", "Second"]
