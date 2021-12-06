from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import CodingLab, LabSubmission
from .serializers import CodingLabSerializer, LabSubmissionSerializer


class CodingLabViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CodingLab.objects.prefetch_related("test_cases")
    serializer_class = CodingLabSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=["post"])
    def submit(self, request, pk=None):
        lab = self.get_object()
        code = (request.data.get("source_code") or "").strip()
        if not code:
            return Response({"detail": "source_code is required."}, status=status.HTTP_400_BAD_REQUEST)
        sub = LabSubmission.objects.create(
            lab=lab,
            student=request.user,
            source_code=code,
            status=LabSubmission.STATUS_PENDING,
            total_cases=lab.test_cases.count(),
        )
        return Response(LabSubmissionSerializer(sub).data, status=status.HTTP_202_ACCEPTED)

    @action(detail=True, methods=["get"])
    def submissions(self, request, pk=None):
        lab = self.get_object()
        qs = LabSubmission.objects.filter(lab=lab, student=request.user)[:20]
        return Response(LabSubmissionSerializer(qs, many=True).data)
