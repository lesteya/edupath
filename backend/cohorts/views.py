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
