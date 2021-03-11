from rest_framework import serializers

from .models import Choice, Question, Quiz, QuizSubmission


class ChoicePublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ["id", "text"]
