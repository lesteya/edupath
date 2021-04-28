import axios from "axios";

import { Course, QAMessageItem, Quiz, QuizResult, StudentSummary } from "../types/lms";

export const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || "/api/v1",
  timeout: 12000,
});
