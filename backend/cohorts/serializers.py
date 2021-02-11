from rest_framework import serializers

from .models import Cohort, ModuleRelease


class ModuleReleaseSerializer(serializers.ModelSerializer):
    module_title = serializers.CharField(source="module.title", read_only=True)
