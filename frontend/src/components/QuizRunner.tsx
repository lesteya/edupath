import React, { useEffect, useState } from "react";

import { quizApi } from "../api/lms";
import { Quiz, QuizResult } from "../types/lms";

export const QuizRunner: React.FC<{ quizId: number }> = ({ quizId }) => {
  const [quiz, setQuiz] = useState<Quiz | null>(null);
  const [answers, setAnswers] = useState<Record<number, number[]>>({});
  const [result, setResult] = useState<QuizResult | null>(null);

  useEffect(() => {
    quizApi.detail(quizId).then((res) => setQuiz(res.data));
  }, [quizId]);

  const toggleChoice = (questionId: number, choiceId: number, isMulti: boolean) => {
    setAnswers((prev) => {
      const existing = prev[questionId] || [];
      if (!isMulti) return { ...prev, [questionId]: [choiceId] };
      const next = existing.includes(choiceId)
        ? existing.filter((id) => id !== choiceId)
        : [...existing, choiceId];
      return { ...prev, [questionId]: next };
    });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await quizApi.submit(quizId, answers);
    setResult(res.data);
  };

  if (!quiz) return <p>Loading quiz...</p>;

  return (
    <section className="quiz-runner">
      <h2>{quiz.title}</h2>
      <p>Pass score: {quiz.pass_score_percent}% | Time limit: {quiz.time_limit_minutes} min</p>
      <form onSubmit={handleSubmit}>
        {quiz.questions.map((q) => (
          <fieldset key={q.id} className="quiz-question">
            <legend>{q.prompt} ({q.points} pt)</legend>
            {q.choices.map((ch) => {
              const checked = (answers[q.id] || []).includes(ch.id);
              const isMulti = q.question_type === "multi_choice";
              return (
                <label key={ch.id} className="quiz-choice">
                  <input
                    type={isMulti ? "checkbox" : "radio"}
                    name={`q-${q.id}`}
                    checked={checked}
                    onChange={() => toggleChoice(q.id, ch.id, isMulti)}
                  />
                  {ch.text}
                </label>
              );
            })}
          </fieldset>
        ))}
        <button type="submit" className="btn btn--primary">Submit answers</button>
      </form>
      {result && (
        <div className={`quiz-result ${result.passed ? "quiz-result--pass" : "quiz-result--fail"}`}>
          Score: {result.score_percent}% ({result.earned_points}/{result.max_points}) —{" "}
          {result.passed ? "Passed" : "Try again"}
        </div>
      )}
    </section>
  );
};
