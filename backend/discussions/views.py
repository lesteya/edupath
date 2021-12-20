from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import DiscussionThread, ThreadReply
from .serializers import DiscussionThreadSerializer, ThreadReplySerializer
from .services import accept_reply


class DiscussionThreadViewSet(viewsets.ModelViewSet):
    serializer_class = DiscussionThreadSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["lesson", "is_resolved"]

    def get_queryset(self):
        return DiscussionThread.objects.select_related("author", "lesson__module__course").prefetch_related(
            "replies__author"
        )

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(detail=True, methods=["post"])
    def reply(self, request, pk=None):
        thread = self.get_object()
        body = (request.data.get("body") or "").strip()
        if not body:
            return Response({"detail": "Reply body is required."}, status=status.HTTP_400_BAD_REQUEST)
        rep = ThreadReply.objects.create(thread=thread, author=request.user, body=body)
        return Response(ThreadReplySerializer(rep).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"], url_path="accept/(?P<reply_id>[0-9]+)")
    def accept(self, request, pk=None, reply_id=None):
        thread = self.get_object()
        rep = ThreadReply.objects.filter(id=reply_id, thread=thread).first()
        if not rep:
            return Response(status=status.HTTP_404_NOT_FOUND)
        try:
            updated = accept_reply(thread=thread, reply=rep, actor=request.user)
        except (ValueError, PermissionError) as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_403_FORBIDDEN)
        return Response(ThreadReplySerializer(updated).data)
