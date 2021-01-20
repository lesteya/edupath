from django.conf import settings
from django.db import models

from courses.models import Lesson


class DiscussionThread(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="threads")
