import re
from typing import Set

from django.db import transaction

from .models import DiscussionThread, ThreadReply

MENTION_RE = re.compile(r"@([a-zA-Z0-9_.-]{2,32})")


def extract_mentions(text: str) -> Set[str]:
    return {m.group(1).lower() for m in MENTION_RE.finditer(text or "")}


@transaction.atomic
def accept_reply(*, thread: DiscussionThread, reply: ThreadReply, actor) -> ThreadReply:
    if reply.thread_id != thread.id:
        raise ValueError("Reply does not belong to target thread.")
    if actor.id != thread.author_id and actor.id != thread.lesson.module.course.instructor_id:
        raise PermissionError("Only thread author or course instructor can accept an answer.")

    ThreadReply.objects.filter(thread=thread, is_accepted_answer=True).update(is_accepted_answer=False)
    reply.is_accepted_answer = True
    reply.save(update_fields=["is_accepted_answer"])
    thread.is_resolved = True
    thread.save(update_fields=["is_resolved"])
    return reply
