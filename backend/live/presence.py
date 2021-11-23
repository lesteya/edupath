"""Active participant tracker for live course Q&A rooms backed by Django cache."""

from typing import List

from django.core.cache import cache

PRESENCE_TTL_SECONDS = 300


def _room_key(course_slug: str) -> str:
    return f"edupath:presence:{course_slug}"


def join_room(course_slug: str, username: str) -> List[str]:
    members = set(cache.get(_room_key(course_slug)) or [])
    members.add(username)
    ordered = sorted(members)
    cache.set(_room_key(course_slug), ordered, timeout=PRESENCE_TTL_SECONDS)
    return ordered


def leave_room(course_slug: str, username: str) -> List[str]:
    members = set(cache.get(_room_key(course_slug)) or [])
    members.discard(username)
    ordered = sorted(members)
    cache.set(_room_key(course_slug), ordered, timeout=PRESENCE_TTL_SECONDS)
    return ordered


def list_room_members(course_slug: str) -> List[str]:
    return list(cache.get(_room_key(course_slug)) or [])
