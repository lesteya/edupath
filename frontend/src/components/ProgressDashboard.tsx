import React from "react";
import { useQuery } from "react-query";

import { progressApi } from "../api/lms";
import { formatStreakLabel } from "../utils/streaks";

export const ProgressDashboard: React.FC = () => {
  const { data, isLoading } = useQuery("studentSummary", () => progressApi.summary().then((r) => r.data));

  if (isLoading || !data) return <p>Loading learning metrics...</p>;

  return (
    <section className="progress-page">
      <h1>Learning Progress</h1>
      <div className="kpi-row">
        <div className="kpi-tile">
          <span>Enrolled Courses</span>
          <strong>{data.enrolled_courses}</strong>
        </div>
        <div className="kpi-tile">
          <span>Completed Lessons</span>
          <strong>{data.completed_lessons}</strong>
        </div>
        <div className="kpi-tile">
          <span>Current Streak</span>
          <strong>{formatStreakLabel(data.current_streak)}</strong>
        </div>
        <div className="kpi-tile">
          <span>Longest Streak</span>
          <strong>{data.longest_streak} days</strong>
        </div>
      </div>
    </section>
  );
};
