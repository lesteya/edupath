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
