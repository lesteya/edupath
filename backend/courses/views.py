from django.db.models import Count, Prefetch
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Course, Enrollment, Lesson, Module
from .serializers import CourseSerializer, EnrollmentSerializer
from .services import CourseService


class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = CourseSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"
    search_fields = ["title", "subtitle", "description"]
    filterset_fields = ["level"]
