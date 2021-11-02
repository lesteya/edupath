from rest_framework import serializers

from .models import Cohort, ModuleRelease


class ModuleReleaseSerializer(serializers.ModelSerializer):
    module_title = serializers.CharField(source="module.title", read_only=True)

    class Meta:
        model = ModuleRelease
        fields = ["id", "module", "module_title", "unlock_date", "due_date"]


class CohortSerializer(serializers.ModelSerializer):
    module_releases = ModuleReleaseSerializer(many=True, read_only=True)
    member_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Cohort
        fields = [
            "id",
            "course",
            "code",
            "name",
            "starts_at",
            "ends_at",
            "max_seats",
            "member_count",
            "is_open",
            "module_releases",
        ]
