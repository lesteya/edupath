from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import CodingLab, LabSubmission
from .serializers import CodingLabSerializer, LabSubmissionSerializer


class CodingLabViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CodingLab.objects.prefetch_related("test_cases")
    serializer_class = CodingLabSerializer
    permission_classes = [permissions.IsAuthenticated]
