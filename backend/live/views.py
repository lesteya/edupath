from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import QAMessage
from .presence import list_room_members


class RoomHistoryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, course_slug: str):
        messages = (
            QAMessage.objects.select_related("author")
            .filter(course__slug=course_slug)
            .order_by("-created_at")[:50]
        )
        return Response(
            {
                "course_slug": course_slug,
                "online_members": list_room_members(course_slug),
                "messages": [
                    {
                        "id": m.id,
                        "author": m.author.username,
                        "body": m.body,
                        "is_pinned": m.is_pinned,
                        "upvotes": m.upvotes,
                        "created_at": m.created_at.isoformat(),
                    }
                    for m in reversed(list(messages))
                ],
            }
        )
