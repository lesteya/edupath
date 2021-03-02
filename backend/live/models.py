from django.conf import settings
from django.db import models

from courses.models import Course


class QAMessage(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="qa_messages")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    body = models.TextField(max_length=1500)
    is_pinned = models.BooleanField(default=False)
    upvotes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        db_table = "live_qa_message"
        ordering = ["-is_pinned", "created_at"]
