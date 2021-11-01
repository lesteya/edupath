import hashlib
import hmac

from django.conf import settings

from assessments.models import Quiz, QuizSubmission
from courses.models import Enrollment
from .models import Certificate


def compute_certificate_hash(*, serial_number: str, student_id: int, course_slug: str) -> str:
    payload = f"{serial_number}:{student_id}:{course_slug}".encode("utf-8")
    return hmac.new(
        settings.CERTIFICATE_SIGNING_SECRET.encode("utf-8"),
        payload,
        hashlib.sha256,
    ).hexdigest()


def check_certificate_eligibility(enrollment: Enrollment) -> dict:
    if enrollment.status != Enrollment.STATUS_COMPLETED:
        return {"eligible": False, "reason": "All course lessons must be completed first."}

    required_quiz_ids = set(Quiz.objects.filter(module__course_id=enrollment.course_id).values_list("id", flat=True))
    if required_quiz_ids:
        passed_ids = set(
            QuizSubmission.objects.filter(
                quiz_id__in=required_quiz_ids,
                student_id=enrollment.student_id,
                passed=True,
            ).values_list("quiz_id", flat=True)
        )
        missing = required_quiz_ids - passed_ids
        if missing:
            return {"eligible": False, "reason": f"{len(missing)} required quiz(zes) not yet passed."}

    return {"eligible": True, "reason": ""}


def issue_certificate(enrollment: Enrollment) -> Certificate:
    existing = Certificate.objects.filter(student=enrollment.student, course=enrollment.course).first()
    if existing:
        return existing

    status_info = check_certificate_eligibility(enrollment)
    if not status_info["eligible"]:
        raise ValueError(status_info["reason"])

    serial = f"EP-{enrollment.course.slug[:8].upper()}-{enrollment.student_id:06d}"
    digest = compute_certificate_hash(
        serial_number=serial,
        student_id=enrollment.student_id,
        course_slug=enrollment.course.slug,
    )
    return Certificate.objects.create(
        serial_number=serial,
        student=enrollment.student,
        course=enrollment.course,
        verification_hash=digest,
    )
