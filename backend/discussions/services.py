import re
from typing import Set

from django.db import transaction

from .models import DiscussionThread, ThreadReply

MENTION_RE = re.compile(r"@([a-zA-Z0-9_.-]{2,32})")


def extract_mentions(text: str) -> Set[str]:
    return {m.group(1) for m in MENTION_RE.finditer(text or "")}
