import pytest

from assessments.rubrics import RubricCriterion, evaluate_rubric, normalize_letter_grade
from courses.recommendations import compute_track_completion, get_next_recommended_courses, missing_prerequisites
from live.moderation import SlidingWindowRateLimiter, count_links, sanitize_qa_message
from progress.leaderboard import LearnerXP, build_leaderboard


def test_skill_track_recommendations_and_completion():
    done = {"python-basics", "django-internals"}
    assert get_next_recommended_courses(track="python-backend", completed_slugs=done) == [
        "postgresql-tuning",
        "async-apis",
    ]
    assert compute_track_completion(track="python-backend", completed_slugs=done) == 50.0
    assert missing_prerequisites(
        course_slug="async-apis",
        prerequisites_map={"async-apis": ["python-basics", "postgresql-tuning"]},
        completed_slugs=done,
    ) == ["postgresql-tuning"]


def test_rubric_evaluation_and_letter_grades():
    criteria = [
        RubricCriterion("correctness", weight=0.6, max_score=10),
        RubricCriterion("tests", weight=0.4, max_score=10),
    ]
    res = evaluate_rubric(criteria, {"correctness": 9, "tests": 8})
    assert res["weighted_percent"] == 86.0
    assert res["passed"] is True
    assert normalize_letter_grade(res["weighted_percent"]) == "B"
    assert normalize_letter_grade(55.0) == "F"


def test_leaderboard_ranks_by_total_xp():
    board = build_leaderboard(
        [
            LearnerXP("kate", lessons_completed=4, quizzes_passed=1, streak_days=5),
            LearnerXP("ivan", lessons_completed=8, quizzes_passed=2, streak_days=10),
        ]
    )
    assert board[0]["username"] == "ivan"
    assert board[0]["rank"] == 1
    assert board[1]["rank"] == 2
