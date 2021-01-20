from django.conf import settings
from django.db import models

from courses.models import Course


class Certificate(models.Model):
    serial_number = models.CharField(max_length=40, unique=True, db_index=True)
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="certificates")
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name="certificates")
    verification_hash = models.CharField(max_length=64)
    issued_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "certificates_certificate"
        unique_together = [("student", "course")]
