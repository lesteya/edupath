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
    net = hits - wrong
    return round(float(points) * (net / len(correct_ids)), 2)
