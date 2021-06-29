from rest_framework import serializers

from .models import CodingLab, LabSubmission, LabTestCase


class VisibleTestCaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTestCase
        fields = ["id", "name", "stdin_data", "expected_stdout", "position"]


class CodingLabSerializer(serializers.ModelSerializer):
    visible_cases = serializers.SerializerMethodField()
