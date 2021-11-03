import React from "react";

export interface ReleaseRow {
  id: number;
  module_title: string;
  unlock_date: string;
  due_date: string | null;
}

export const CohortSchedule: React.FC<{ releases: ReleaseRow[] }> = ({ releases }) => {
  const today = new Date().toISOString().slice(0, 10);

  return (
    <section className="cohort-schedule">
      <h2>Module Release Calendar</h2>
      <ol className="release-list">
        {releases.map((rel) => {
          const unlocked = rel.unlock_date <= today;
          return (
            <li key={rel.id} className={unlocked ? "release-item release-item--open" : "release-item"}>
              <div>
                <strong>{rel.module_title}</strong>
                <span className="muted">Unlocks {rel.unlock_date}</span>
              </div>
              <span>{rel.due_date ? `Due ${rel.due_date}` : "Self-paced"}</span>
            </li>
          );
        })}
      </ol>
    </section>
  );
};
