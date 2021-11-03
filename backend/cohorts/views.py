from django.db.models import Count
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Cohort, CohortMember
from .serializers import CohortSerializer


class CohortViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = CohortSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = "code"

    def get_queryset(self):
        return (
            Cohort.objects.select_related("course")
            .prefetch_related("module_releases__module")
            .annotate(member_count=Count("members"))
        )

    @action(detail=True, methods=["post"])
    def join(self, request, code=None):
        cohort = self.get_object()
        if not cohort.is_open:
            return Response({"detail": "Cohort enrollment is closed."}, status=status.HTTP_400_BAD_REQUEST)
        if cohort.members.count() >= cohort.max_seats:
            return Response({"detail": "Cohort is full."}, status=status.HTTP_409_CONFLICT)
        member, created = CohortMember.objects.get_or_create(cohort=cohort, user=request.user)
        return Response(
            {"cohort": cohort.code, "joined": True, "created": created},
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )
