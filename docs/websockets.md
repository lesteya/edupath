# Real-Time Q&A Rooms

## Connection Flow

Nginx upgrades `/ws/` requests to Daphne (`proxy_http_version 1.1`, `Upgrade`/`Connection`
headers, 3600s read timeout). `CourseQAConsumer` authenticates the session user, joins
`course_qa_<slug>`, updates Redis room presence, and broadcasts new Q&A messages.

## Backpressure Settings

`CHANNEL_LAYERS` configures `capacity: 1500` and `expiry: 60` seconds per channel to
bound Redis memory during busy live webinar sessions.
