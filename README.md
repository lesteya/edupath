# EduPath

Online learning platform with structured courses, auto-graded quizzes, live WebSocket Q&A
rooms, verifiable completion certificates, and learning analytics built with Django,
Django Channels, DRF, PostgreSQL, Redis, and React + TypeScript.

## Architecture

```
React 17 + TypeScript + React Query
          |               |
      HTTP /api/      WS /ws/
          |               |
          v               v
       Nginx (HTTP + WS Upgrade)
                  |
                  v
     Daphne ASGI (Django + Channels)
        |                    |
        v                    v
   PostgreSQL              Redis
(courses, quizzes,    (channel layer,
 certs, progress)     cache, presence)
```

## Key Features

- **Course & Syllabus Engine**: Multi-module courses, video/article/lab lessons, time-spent tracking, and automatic course completion.
- **Auto-Graded Assessments**: Single-choice and partial-credit multi-choice scoring with per-quiz attempt limits and pass thresholds.
- **Live Lesson Q&A**: Django Channels `AsyncJsonWebsocketConsumer` broadcasting real-time questions and online participant presence.
- **Verifiable Certificates**: HMAC-SHA256 signed serial certificates gated on lesson completion and quiz mastery.
- **Learning Analytics**: Daily study streaks, longest streak tracking, and instructor lesson drop-off funnels.

## Tech Stack

- **Backend**: Python 3.9, Django 3.2, DRF, Django Channels 3, Daphne, PostgreSQL 13, Redis 6
- **Frontend**: React 17, TypeScript 4.5, React Query 3, Axios, Nginx
- **Testing & CI**: pytest-django, pytest-asyncio, Jest, tsc, flake8, GitHub Actions

## Local Setup

```bash
cp .env.example .env
make up
make migrate
```

- Web App: `http://localhost:3000`
- REST API: `http://localhost:8000/api/v1/`
- WebSocket Q&A: `ws://localhost:8000/ws/courses/<slug>/qa/`

## Documentation

- [Architecture Overview](docs/architecture.md)
- [Real-Time Q&A Rooms](docs/websockets.md)
- [Quiz Grading Engine](docs/grading-engine.md)
