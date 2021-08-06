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
