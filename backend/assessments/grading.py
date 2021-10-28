"""Auto-grading engine for single-choice and partial-credit multi-choice quizzes."""

from typing import Dict, List, Set

from django.db import transaction

from .models import Question, Quiz, QuizSubmission


def score_question(*, question_type: str, points: float, correct_ids: Set[int], selected_ids: Set[int]) -> float:
    if not correct_ids:
        return 0.0
    if question_type == Question.TYPE_SINGLE:
        return float(points) if selected_ids == correct_ids else 0.0

    # Multi-choice partial credit with wrong-selection penalty clamped at 0
    hits = len(selected_ids & correct_ids)
    wrong = len(selected_ids - correct_ids)
    net = max(0, hits - wrong)
    return round(float(points) * (net / len(correct_ids)), 2)


@transaction.atomic
def grade_quiz_submission(*, quiz: Quiz, student, answers: Dict[int, List[int]]) -> QuizSubmission:
    prev_attempts = QuizSubmission.objects.filter(quiz=quiz, student=student).count()
    if prev_attempts >= quiz.max_attempts:
        raise ValueError(f"Maximum attempts ({quiz.max_attempts}) reached for quiz '{quiz.title}'.")

    questions = list(quiz.questions.prefetch_related("choices"))
    earned = 0.0
    total = 0.0
    for q in questions:
        total += float(q.points)
        correct_ids = {c.id for c in q.choices.all() if c.is_correct}
        selected = {int(cid) for cid in answers.get(q.id, answers.get(str(q.id), []))}
        earned += score_question(
            question_type=q.question_type,
            points=float(q.points),
            correct_ids=correct_ids,
            selected_ids=selected,
        )

    score_pct = round((earned / total) * 100.0, 2) if total > 0 else 0.0
    passed = score_pct >= float(quiz.pass_score_percent)
    return QuizSubmission.objects.create(
        quiz=quiz,
        student=student,
        attempt_number=prev_attempts + 1,
        earned_points=round(earned, 2),
        max_points=round(total, 2),
        score_percent=score_pct,
        passed=passed,
    )
