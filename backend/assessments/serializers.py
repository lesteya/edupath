from rest_framework import serializers

from .models import Choice, Question, Quiz, QuizSubmission


class ChoicePublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ["id", "text"]


class QuestionPublicSerializer(serializers.ModelSerializer):
    choices = ChoicePublicSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ["id", "prompt", "question_type", "points", "position", "choices"]


class QuizDetailSerializer(serializers.ModelSerializer):
    questions = QuestionPublicSerializer(many=True, read_only=True)

    class Meta:
        model = Quiz
        fields = ["id", "title", "time_limit_minutes", "pass_score_percent", "max_attempts", "questions"]
