import React, { useEffect, useRef, useState } from "react";
import { useParams } from "react-router-dom";

import { coursesApi } from "../api/lms";
import { Course, Lesson } from "../types/lms";
import { formatDuration } from "../utils/streaks";
import { LiveQAPanel } from "./LiveQAPanel";

export const LessonPlayer: React.FC = () => {
  const { slug } = useParams<{ slug: string }>();
  const [course, setCourse] = useState<Course | null>(null);
  const [activeLesson, setActiveLesson] = useState<Lesson | null>(null);
  const [progressPct, setProgressPct] = useState<number>(0);
  const startedAtRef = useRef<number>(Date.now());

  useEffect(() => {
    coursesApi.detail(slug).then((res) => {
      setCourse(res.data);
      const firstLesson = res.data.modules[0]?.lessons[0] || null;
      setActiveLesson(firstLesson);
      startedAtRef.current = Date.now();
    });
  }, [slug]);

  const handleComplete = async () => {
    if (!course || !activeLesson) return;
    const elapsedSec = Math.max(1, Math.floor((Date.now() - startedAtRef.current) / 1000));
    const res = await coursesApi.completeLesson(course.slug, activeLesson.id, elapsedSec);
    setProgressPct(res.data.progress_percent || 0);
  };

  if (!course) return <p>Loading course...</p>;

  return (
    <div className="player-layout">
      <aside className="syllabus">
        <h2>{course.title}</h2>
        <p className="progress-label">Progress: {progressPct}%</p>
        {course.modules.map((mod) => (
          <div key={mod.id} className="syllabus__module">
            <h3>{mod.title}</h3>
            <ul>
              {mod.lessons.map((lesson) => (
                <li key={lesson.id}>
                  <button
                    type="button"
                    className={activeLesson?.id === lesson.id ? "lesson-btn lesson-btn--active" : "lesson-btn"}
                    onClick={() => {
                      setActiveLesson(lesson);
                      startedAtRef.current = Date.now();
                    }}
                  >
                    <span>{lesson.title}</span>
                    <small>{formatDuration(lesson.duration_minutes)}</small>
                  </button>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </aside>

      <main className="lesson-stage">
        {activeLesson ? (
          <>
            <h1>{activeLesson.title}</h1>
            <div className="lesson-body">{activeLesson.content_markdown}</div>
            <button type="button" className="btn btn--primary" onClick={handleComplete}>
              Mark lesson completed
            </button>
          </>
        ) : (
          <p>Select a lesson from the syllabus.</p>
        )}
        <LiveQAPanel courseSlug={course.slug} />
      </main>
    </div>
  );
};
