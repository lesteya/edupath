from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from courses.models import Enrollment
from .generator import compute_certificate_hash, issue_certificate
from .models import Certificate


class CertificateIssueView(APIView):
    permission_classes = [permissions.IsAuthenticated]
