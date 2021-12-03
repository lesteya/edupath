import React, { useState } from "react";
import { useQuery } from "react-query";
import { Link } from "react-router-dom";

import { coursesApi } from "../api/lms";

export const CourseCatalog: React.FC = () => {
  const [level, setLevel] = useState("");
  const { data, isLoading } = useQuery(["courses", level], () =>
    coursesApi.list(level || undefined).then((r) => r.data.results)
  );

  return (
    <section className="catalog">
      <header className="catalog__header">
        <h1>Course Catalog</h1>
        <select value={level} onChange={(e) => setLevel(e.target.value)}>
          <option value="">All levels</option>
          <option value="beginner">Beginner</option>
          <option value="intermediate">Intermediate</option>
          <option value="advanced">Advanced</option>
        </select>
      </header>

      {isLoading ? (
        <p>Loading courses...</p>
      ) : (
        <div className="course-grid">
          {(data || []).map((course) => (
            <Link key={course.slug} to={`/courses/${course.slug}`} className="course-card">
              <span className="badge">{course.level}</span>
              <h2>{course.title}</h2>
              <p>{course.subtitle}</p>
              <div className="course-card__meta">
                <span>{course.lesson_count} lessons</span>
                <span>{course.estimated_hours}h</span>
              </div>
            </Link>
          ))}
        </div>
      )}
    </section>
  );
};
