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
