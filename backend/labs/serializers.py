from rest_framework import serializers

from .models import CodingLab, LabSubmission, LabTestCase


class VisibleTestCaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTestCase
        fields = ["id", "name", "stdin_data", "expected_stdout", "position"]


class CodingLabSerializer(serializers.ModelSerializer):
    visible_cases = serializers.SerializerMethodField()

    class Meta:
        model = CodingLab
        fields = ["id", "lesson", "language", "starter_code", "time_limit_ms", "memory_limit_mb", "visible_cases"]
