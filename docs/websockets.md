# Real-Time Q&A Rooms

## Connection Flow

Nginx upgrades `/ws/` requests to Daphne (`proxy_http_version 1.1`, `Upgrade`/`Connection`
headers, 3600s read timeout). `CourseQAConsumer` authenticates the session user, joins
`course_qa_<slug>`, updates Redis room presence, and broadcasts new Q&A messages.

