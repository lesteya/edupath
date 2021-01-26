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

