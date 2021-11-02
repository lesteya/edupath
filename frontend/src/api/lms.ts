import axios from "axios";

import { Course, QAMessageItem, Quiz, QuizResult, StudentSummary } from "../types/lms";

export const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || "/api/v1",
  timeout: 12000,
});

api.interceptors.request.use((config) => {
  const token = window.localStorage.getItem("ep_access_token");
  if (token) {
    config.headers = config.headers || {};
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const coursesApi = {
  list: (level?: string) =>
    api.get<{ results: Course[] }>("/courses/", { params: level ? { level } : {} }),
  detail: (slug: string) => api.get<Course>(`/courses/${slug}/`),
  enroll: (slug: string) => api.post(`/courses/${slug}/enroll/`),
  completeLesson: (slug: string, lessonId: number, timeSpentSeconds: number) =>
    api.post(`/courses/${slug}/lessons/${lessonId}/complete/`, { time_spent_seconds: timeSpentSeconds }),
};

export const quizApi = {
  detail: (quizId: number) => api.get<Quiz>(`/assessments/quizzes/${quizId}/`),
  submit: (quizId: number, answers: Record<number, number[]>) =>
    api.post<QuizResult>(`/assessments/quizzes/${quizId}/submit/`, { answers }),
};

export const liveApi = {
  history: (courseSlug: string) =>
    api.get<{ online_members: string[]; messages: QAMessageItem[] }>(`/live/rooms/${courseSlug}/history/`),
};

export const progressApi = {
  summary: () => api.get<StudentSummary>("/progress/me/"),
  issueCertificate: (courseSlug: string) => api.post(`/certificates/issue/${courseSlug}/`),
};
