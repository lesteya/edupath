from django.conf import settings
from django.db import models

from courses.models import Module


class Quiz(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name="quizzes")
    title = models.CharField(max_length=180)
    time_limit_minutes = models.PositiveSmallIntegerField(default=20)
    pass_score_percent = models.PositiveSmallIntegerField(default=70)
    max_attempts = models.PositiveSmallIntegerField(default=3)

    class Meta:
        db_table = "assessments_quiz"

    def __str__(self) -> str:
        return self.title


class Question(models.Model):
    TYPE_SINGLE = "single_choice"
    TYPE_MULTI = "multi_choice"

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name="questions")
    prompt = models.TextField()
    question_type = models.CharField(max_length=20, default=TYPE_SINGLE)
    points = models.PositiveSmallIntegerField(default=1)
    position = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = "assessments_question"
        ordering = ["position", "id"]


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="choices")
    text = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)

    class Meta:
        db_table = "assessments_choice"


class QuizSubmission(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name="submissions")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="quiz_submissions")
    attempt_number = models.PositiveSmallIntegerField(default=1)
    earned_points = models.FloatField(default=0.0)
    max_points = models.FloatField(default=0.0)
    score_percent = models.FloatField(default=0.0)
    passed = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "assessments_submission"
        ordering = ["-submitted_at"]
        indexes = [models.Index(fields=["quiz", "student"])]
