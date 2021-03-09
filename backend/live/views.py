from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import QAMessage
from .presence import list_room_members


class RoomHistoryView(APIView):
    permission_classes = [permissions.IsAuthenticated]
