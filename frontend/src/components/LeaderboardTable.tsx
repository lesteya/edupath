import React from "react";

export interface LeaderboardRow {
  rank: number;
  username: string;
  total_xp: number;
  lessons_completed: number;
  quizzes_passed: number;
  streak_days: number;
}

export const LeaderboardTable: React.FC<{ rows: LeaderboardRow[] }> = ({ rows }) => {
  return (
    <table className="leaderboard-table">
      <thead>
        <tr>
          <th>#</th>
          <th>Learner</th>
          <th>XP</th>
          <th>Lessons</th>
          <th>Quizzes</th>
          <th>Streak</th>
        </tr>
      </thead>
      <tbody>
        {rows.map((r) => (
          <tr key={r.username}>
            <td>{r.rank}</td>
            <td>{r.username}</td>
            <td><strong>{r.total_xp}</strong></td>
            <td>{r.lessons_completed}</td>
            <td>{r.quizzes_passed}</td>
            <td>{r.streak_days}d</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
};
