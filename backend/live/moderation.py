"""Rate limiting and basic content sanitization for live Q&A chat."""

import re
import time
from collections import deque
from typing import Deque, Dict

URL_PATTERN = re.compile(r"https?://\S+", re.IGNORECASE)
WHITESPACE_PATTERN = re.compile(r"\s+")


def sanitize_qa_message(raw_text: str, *, max_length: int = 1500) -> str:
    cleaned = WHITESPACE_PATTERN.sub(" ", (raw_text or "").strip())
    if not cleaned:
        raise ValueError("Message cannot be empty.")
    return cleaned[:max_length]


def count_links(text: str) -> int:
    return len(URL_PATTERN.findall(text or ""))


class SlidingWindowRateLimiter:
    def __init__(self, *, max_messages: int = 6, window_seconds: float = 30.0):
        self.max_messages = max_messages
        self.window_seconds = window_seconds
        self._buckets: Dict[str, Deque[float]] = {}

    def allow(self, key: str, *, now: float = None) -> bool:
        ts = now if now is not None else time.monotonic()
        q = self._buckets.setdefault(key, deque())
        cutoff = ts - self.window_seconds
        while q and q[0] <= cutoff:
            q.popleft()
        if len(q) >= self.max_messages:
            return False
        q.append(ts)
        return True
