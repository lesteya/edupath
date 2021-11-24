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

    def get_visible_cases(self, obj):
        qs = obj.test_cases.filter(is_hidden=False)
        return VisibleTestCaseSerializer(qs, many=True).data


class LabSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabSubmission
        fields = ["id", "lab", "status", "passed_cases", "total_cases", "runtime_ms", "created_at"]
