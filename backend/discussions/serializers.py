from rest_framework import serializers

from .models import DiscussionThread, ThreadReply


class ThreadReplySerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = ThreadReply
        fields = ["id", "author_name", "body", "is_accepted_answer", "created_at"]


class DiscussionThreadSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.username", read_only=True)
    replies = ThreadReplySerializer(many=True, read_only=True)

    class Meta:
        model = DiscussionThread
        fields = ["id", "lesson", "author_name", "title", "body", "is_resolved", "replies", "created_at"]
