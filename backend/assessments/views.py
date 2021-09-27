from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .grading import grade_quiz_submission
from .models import Quiz
from .serializers import QuizDetailSerializer, QuizSubmissionSerializer


class QuizViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Quiz.objects.prefetch_related("questions__choices")
    serializer_class = QuizDetailSerializer
    permission_classes = [permissions.IsAuthenticated]
