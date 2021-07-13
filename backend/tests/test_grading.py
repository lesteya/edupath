import pytest

from assessments.grading import grade_quiz_submission, score_question
from assessments.models import Choice, Question, Quiz


def test_score_question_single_and_partial_multi():
    assert score_question(question_type=Question.TYPE_SINGLE, points=2, correct_ids={1}, selected_ids={1}) == 2.0
    assert score_question(question_type=Question.TYPE_SINGLE, points=2, correct_ids={1}, selected_ids={2}) == 0.0
    assert score_question(question_type=Question.TYPE_MULTI, points=4, correct_ids={1, 2}, selected_ids={1}) == 2.0
    assert score_question(question_type=Question.TYPE_MULTI, points=4, correct_ids={1, 2}, selected_ids={1, 3}) == 0.0
