import React from "react";

export interface LeaderboardRow {
  rank: number;
  username: string;
  total_xp: number;
  lessons_completed: number;
  quizzes_passed: number;
  streak_days: number;
}
