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
