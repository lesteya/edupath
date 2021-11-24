export interface Lesson {
  id: number;
  slug: string;
  title: string;
  kind: "video" | "article" | "lab";
  content_markdown: string;
  video_url: string;
  duration_minutes: number;
  position: number;
}

export interface CourseModule {
  id: number;
  title: string;
  position: number;
  lessons: Lesson[];
}

export interface Course {
  id: number;
  slug: string;
  title: string;
  subtitle: string;
  description: string;
  level: "beginner" | "intermediate" | "advanced";
  instructor_name: string;
  estimated_hours: number;
  lesson_count: number;
  modules: CourseModule[];
}

export interface QuizQuestion {
  id: number;
  prompt: string;
  question_type: "single_choice" | "multi_choice";
  points: number;
  choices: Array<{ id: number; text: string }>;
}

export interface Quiz {
  id: number;
  title: string;
  time_limit_minutes: number;
  pass_score_percent: number;
  max_attempts: number;
  questions: QuizQuestion[];
}

export interface QuizResult {
  id: number;
  attempt_number: number;
  earned_points: number;
  max_points: number;
  score_percent: number;
  passed: boolean;
}

export interface QAMessageItem {
  id: number;
  author: string;
  body: string;
  is_pinned: boolean;
  created_at: string;
}

export interface StudentSummary {
  enrolled_courses: number;
  completed_courses: number;
  completed_lessons: number;
  current_streak: number;
  longest_streak: number;
  active_days: number;
}
