from django.db import transaction
from django.utils import timezone

from .models import Course, Enrollment, Lesson, LessonCompletion


class CourseService:
    @staticmethod
    @transaction.atomic
    def enroll_student(*, student, course: Course) -> Enrollment:
        if not course.is_published:
            raise ValueError("Cannot enroll in an unpublished course.")
        enrollment, _ = Enrollment.objects.get_or_create(student=student, course=course)
        if enrollment.status == Enrollment.STATUS_DROPPED:
            enrollment.status = Enrollment.STATUS_ACTIVE
            enrollment.save(update_fields=["status"])
        return enrollment
