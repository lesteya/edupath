# Deployment Notes

## ASGI Process Management

Run Daphne behind Nginx with WebSocket keepalive timeouts of at least 3600 seconds.
Scale horizontally by running multiple Daphne replicas sharing the same `channels-redis`
instance so group broadcasts fan out across all connected browser tabs.

## Database Indexing

Migrations add composite indexes on `(course, status)` for enrollment counts and
`(quiz, student)` for attempt-limit checks under concurrent exam submissions.
