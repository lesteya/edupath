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

    @action(
        detail=True,
        methods=["post"],
        url_path="lessons/(?P<lesson_id>[0-9]+)/complete",
        permission_classes=[permissions.IsAuthenticated],
    )
    def complete_lesson(self, request, slug=None, lesson_id=None):
        course = self.get_object()
        enrollment = Enrollment.objects.filter(student=request.user, course=course).first()
        if not enrollment:
            return Response({"detail": "Enroll before completing lessons."}, status=status.HTTP_403_FORBIDDEN)
        lesson = Lesson.objects.filter(id=lesson_id, module__course=course).first()
        if not lesson:
            return Response(status=status.HTTP_404_NOT_FOUND)
        spent = int(request.data.get("time_spent_seconds", 0) or 0)
        summary = CourseService.mark_lesson_complete(enrollment=enrollment, lesson=lesson, time_spent_seconds=spent)
        return Response(summary)
