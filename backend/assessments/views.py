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

    @action(detail=True, methods=["post"])
    def submit(self, request, pk=None):
        quiz = self.get_object()
        answers = request.data.get("answers")
        if not isinstance(answers, dict):
            return Response({"detail": "answers object is required."}, status=status.HTTP_400_BAD_REQUEST)
        try:
            submission = grade_quiz_submission(quiz=quiz, student=request.user, answers=answers)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(QuizSubmissionSerializer(submission).data, status=status.HTTP_201_CREATED)
