# EduPath Architecture

## ASGI Stack

EduPath serves both REST endpoints and WebSocket Q&A rooms through a unified Django 3.2
ASGI application backed by Daphne and `channels-redis`.

