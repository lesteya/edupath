"""Active participant tracker for live course Q&A rooms backed by Django cache."""

from typing import List

from django.core.cache import cache

PRESENCE_TTL_SECONDS = 120


def _room_key(course_slug: str) -> str:
    return f"edupath:presence:{course_slug}"
