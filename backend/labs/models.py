from django.conf import settings
from django.db import models

from courses.models import Lesson


class CodingLab(models.Model):
    lesson = models.OneToOneField(Lesson, on_delete=models.CASCADE, related_name="coding_lab")
    language = models.CharField(max_length=24, default="python")
    starter_code = models.TextField()
    time_limit_ms = models.PositiveIntegerField(default=2000)
    memory_limit_mb = models.PositiveIntegerField(default=128)

    class Meta:
        db_table = "labs_coding_lab"


class LabTestCase(models.Model):
    lab = models.ForeignKey(CodingLab, on_delete=models.CASCADE, related_name="test_cases")
    name = models.CharField(max_length=100)
    stdin_data = models.TextField(blank=True)
    expected_stdout = models.TextField()
    is_hidden = models.BooleanField(default=False)
    position = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = "labs_test_case"
        ordering = ["position", "id"]


class LabSubmission(models.Model):
    STATUS_PENDING = "pending"
    STATUS_PASSED = "passed"
    STATUS_FAILED = "failed"
    STATUS_TIMEOUT = "timeout"

    lab = models.ForeignKey(CodingLab, on_delete=models.CASCADE, related_name="submissions")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    source_code = models.TextField()
    status = models.CharField(max_length=16, default=STATUS_PENDING)
    passed_cases = models.PositiveSmallIntegerField(default=0)
    total_cases = models.PositiveSmallIntegerField(default=0)
    runtime_ms = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "labs_submission"
        ordering = ["-created_at"]
