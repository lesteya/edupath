import pytest

from courses.models import Enrollment
from courses.services import CourseService


@pytest.mark.django_db
def test_enroll_and_complete_all_lessons_completes_course(student, sample_course):
    enrollment = CourseService.enroll_student(student=student, course=sample_course)
    lessons = list(sample_course.modules.first().lessons.order_by("position"))

    s1 = CourseService.mark_lesson_complete(enrollment=enrollment, lesson=lessons[0], time_spent_seconds=300)
    assert s1["progress_percent"] == 50.0
    assert s1["course_completed"] is False

    s2 = CourseService.mark_lesson_complete(enrollment=enrollment, lesson=lessons[1], time_spent_seconds=420)
    assert s2["progress_percent"] == 100.0
    assert s2["course_completed"] is True
    enrollment.refresh_from_db()
    assert enrollment.status == Enrollment.STATUS_COMPLETED


@pytest.mark.django_db
def test_cannot_enroll_in_draft_course(student, sample_course):
    sample_course.is_published = False
    sample_course.save()
    with pytest.raises(ValueError, match="unpublished"):
        CourseService.enroll_student(student=student, course=sample_course)
