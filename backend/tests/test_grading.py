import pytest

from assessments.grading import grade_quiz_submission, score_question
from assessments.models import Choice, Question, Quiz


def test_score_question_single_and_partial_multi():
    assert score_question(question_type=Question.TYPE_SINGLE, points=2, correct_ids={1}, selected_ids={1}) == 2.0
    assert score_question(question_type=Question.TYPE_SINGLE, points=2, correct_ids={1}, selected_ids={2}) == 0.0
    assert score_question(question_type=Question.TYPE_MULTI, points=4, correct_ids={1, 2}, selected_ids={1}) == 2.0
    assert score_question(question_type=Question.TYPE_MULTI, points=4, correct_ids={1, 2}, selected_ids={1, 3}) == 0.0


@pytest.mark.django_db
def test_grade_quiz_submission_enforces_max_attempts(student, sample_course):
    mod = sample_course.modules.first()
    quiz = Quiz.objects.create(module=mod, title="ORM Check", pass_score_percent=70, max_attempts=2)
    q = Question.objects.create(quiz=quiz, prompt="Which locks rows?", question_type=Question.TYPE_SINGLE, points=2)
    c_ok = Choice.objects.create(question=q, text="select_for_update()", is_correct=True)
    c_bad = Choice.objects.create(question=q, text="only()", is_correct=False)

    sub1 = grade_quiz_submission(quiz=quiz, student=student, answers={q.id: [c_bad.id]})
    assert sub1.passed is False
    sub2 = grade_quiz_submission(quiz=quiz, student=student, answers={q.id: [c_ok.id]})
    assert sub2.passed is True
    assert sub2.score_percent == 100.0

    with pytest.raises(ValueError, match="Maximum attempts"):
        grade_quiz_submission(quiz=quiz, student=student, answers={q.id: [c_ok.id]})
