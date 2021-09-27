"""Cohort XP scoring and anonymized leaderboard ranking."""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class LearnerXP:
    username: str
    lessons_completed: int
    quizzes_passed: int
    streak_days: int
