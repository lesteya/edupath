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
