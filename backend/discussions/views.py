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
