from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from courses.models import Enrollment
from .generator import compute_certificate_hash, issue_certificate
from .models import Certificate


class CertificateIssueView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, course_slug: str):
        enrollment = Enrollment.objects.select_related("course", "student").filter(
            student=request.user, course__slug=course_slug
        ).first()
        if not enrollment:
            return Response({"detail": "Enrollment not found."}, status=status.HTTP_404_NOT_FOUND)
        try:
            cert = issue_certificate(enrollment)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {
                "serial_number": cert.serial_number,
                "course_slug": cert.course.slug,
                "course_title": cert.course.title,
                "verification_hash": cert.verification_hash,
                "issued_at": cert.issued_at.isoformat(),
            },
            status=status.HTTP_201_CREATED,
        )


class CertificateVerifyView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, serial_number: str):
        cert = Certificate.objects.select_related("student", "course").filter(serial_number=serial_number).first()
        if not cert:
            return Response({"valid": False}, status=status.HTTP_404_NOT_FOUND)
        expected = compute_certificate_hash(
            serial_number=cert.serial_number,
            student_id=cert.student_id,
            course_slug=cert.course.slug,
        )
        valid = hmac_equals(expected, cert.verification_hash)
        return Response(
            {
                "valid": valid,
                "serial_number": cert.serial_number,
                "student_username": cert.student.username,
                "course_title": cert.course.title,
                "issued_at": cert.issued_at.isoformat(),
            }
        )


def hmac_equals(a: str, b: str) -> bool:
    import hmac

    return hmac.compare_digest(a, b)
