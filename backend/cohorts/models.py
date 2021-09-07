from django.conf import settings
from django.db import models

from courses.models import Course, Module


class Cohort(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="cohorts")
    code = models.CharField(max_length=32, unique=True)
    name = models.CharField(max_length=140)
    starts_at = models.DateField()
    ends_at = models.DateField()
    max_seats = models.PositiveSmallIntegerField(default=40)
    is_open = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "cohorts_cohort"
        ordering = ["-starts_at"]

    def __str__(self) -> str:
        return f"{self.code} ({self.course.slug})"


class CohortMember(models.Model):
    ROLE_STUDENT = "student"
    ROLE_MENTOR = "mentor"

    cohort = models.ForeignKey(Cohort, on_delete=models.CASCADE, related_name="members")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="cohort_memberships")
    role = models.CharField(max_length=16, default=ROLE_STUDENT)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "cohorts_member"
        unique_together = [("cohort", "user")]


class ModuleRelease(models.Model):
    cohort = models.ForeignKey(Cohort, on_delete=models.CASCADE, related_name="module_releases")
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    unlock_date = models.DateField()
    due_date = models.DateField(null=True, blank=True)

    class Meta:
        db_table = "cohorts_module_release"
        unique_together = [("cohort", "module")]
        ordering = ["unlock_date"]
