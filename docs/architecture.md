# EduPath Architecture

## ASGI Stack

EduPath serves both REST endpoints and WebSocket Q&A rooms through a unified Django 3.2
ASGI application backed by Daphne and `channels-redis`.

## Core Apps

- `courses`: Hierarchical Course -> Module -> Lesson model, enrollment lifecycle, and completion progress.
- `assessments`: Timed quizzes supporting single-choice and partial-credit multi-choice grading with attempt limits.
- `certificates`: Eligibility validation and HMAC-SHA256 verifiable completion certificates.
- `live`: Real-time per-course Q&A WebSocket rooms (`CourseQAConsumer`) with Redis-backed online presence.
- `progress`: Student daily learning streaks and per-lesson course drop-off funnels.
