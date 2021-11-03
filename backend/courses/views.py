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

    def get_queryset(self):
        return (
            Course.objects.filter(is_published=True)
            .select_related("instructor")
            .prefetch_related(Prefetch("modules", queryset=Module.objects.prefetch_related("lessons")))
            .annotate(lesson_count=Count("modules__lessons", distinct=True))
        )

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def enroll(self, request, slug=None):
        course = self.get_object()
        try:
            enrollment = CourseService.enroll_student(student=request.user, course=course)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(EnrollmentSerializer(enrollment).data, status=status.HTTP_201_CREATED)
