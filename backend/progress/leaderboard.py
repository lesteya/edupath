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
        return self.lessons_completed * 25 + self.quizzes_passed * 60 + min(self.streak_days, 30) * 10


def build_leaderboard(entries: List[LearnerXP], *, limit: int = 20) -> List[dict]:
    ranked = sorted(entries, key=lambda e: (-e.total_xp, -e.quizzes_passed, e.username))[:limit]
    return [
        {
            "rank": idx,
            "username": item.username,
            "total_xp": item.total_xp,
            "lessons_completed": item.lessons_completed,
            "quizzes_passed": item.quizzes_passed,
            "streak_days": item.streak_days,
        }
        for idx, item in enumerate(ranked, start=1)
    ]
