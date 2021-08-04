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
