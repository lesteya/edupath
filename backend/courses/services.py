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

    @staticmethod
    @transaction.atomic
    def mark_lesson_complete(*, enrollment: Enrollment, lesson: Lesson, time_spent_seconds: int = 0) -> dict:
        if lesson.module.course_id != enrollment.course_id:
            raise ValueError("Lesson does not belong to enrolled course.")

        completion, created = LessonCompletion.objects.get_or_create(
            enrollment=enrollment,
            lesson=lesson,
            defaults={"time_spent_seconds": max(0, time_spent_seconds)},
        )
        if not created and time_spent_seconds > 0:
            completion.time_spent_seconds += time_spent_seconds
            completion.save(update_fields=["time_spent_seconds"])

        total_lessons = Lesson.objects.filter(module__course_id=enrollment.course_id).count()
        done_lessons = LessonCompletion.objects.filter(enrollment=enrollment).count()
        pct = round((done_lessons / total_lessons) * 100.0, 1) if total_lessons else 0.0

        if total_lessons > 0 and done_lessons >= total_lessons and enrollment.status != Enrollment.STATUS_COMPLETED:
            enrollment.status = Enrollment.STATUS_COMPLETED
            enrollment.completed_at = timezone.now()
            enrollment.save(update_fields=["status", "completed_at"])

        return {
            "lesson_id": lesson.id,
            "completed_lessons": done_lessons,
            "total_lessons": total_lessons,
            "progress_percent": pct,
            "course_completed": enrollment.status == Enrollment.STATUS_COMPLETED,
        }
