"""Cohort XP scoring and anonymized leaderboard ranking."""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class LearnerXP:
    username: str
    lessons_completed: int
    quizzes_passed: int
    streak_days: int

    @property
    def total_xp(self) -> int:
        return self.lessons_completed * 25 + self.quizzes_passed * 60 + self.streak_days * 10
