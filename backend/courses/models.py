from django.conf import settings
from django.db import models


class Course(models.Model):
    LEVEL_BEGINNER = "beginner"
