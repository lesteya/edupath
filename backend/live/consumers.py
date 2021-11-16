from channels.db import database_sync_to_async
from channels.generic.websocket import AsyncJsonWebsocketConsumer

from courses.models import Course
from .models import QAMessage
from .presence import join_room, leave_room


class CourseQAConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.course_slug = self.scope["url_route"]["kwargs"]["course_slug"]
        self.group_name = f"course_qa_{self.course_slug}"
        user = self.scope.get("user")
        if not user or not user.is_authenticated:
            await self.close(code=4401)
            return

        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()
        members = await database_sync_to_async(join_room)(self.course_slug, user.username)
        await self.channel_layer.group_send(
            self.group_name,
            {"type": "presence.update", "members": members},
        )

    async def disconnect(self, close_code):
        user = self.scope.get("user")
        if user and user.is_authenticated:
            members = await database_sync_to_async(leave_room)(self.course_slug, user.username)
            await self.channel_layer.group_send(
                self.group_name,
                {"type": "presence.update", "members": members},
            )
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive_json(self, content, **kwargs):
        action = content.get("action")
        if action == "post_message":
            body = (content.get("body") or "").strip()
            if not body:
                return
            saved = await self._persist_message(self.scope["user"], body[:1500])
            await self.channel_layer.group_send(
                self.group_name,
                {"type": "qa.message", "message": saved},
            )

    async def qa_message(self, event):
        await self.send_json({"event": "message", "data": event["message"]})

    async def presence_update(self, event):
        await self.send_json({"event": "presence", "members": event["members"]})

    @database_sync_to_async
    def _persist_message(self, user, body: str) -> dict:
        course = Course.objects.get(slug=self.course_slug)
        msg = QAMessage.objects.create(course=course, author=user, body=body)
        return {
            "id": msg.id,
            "author": user.username,
            "body": msg.body,
            "is_pinned": msg.is_pinned,
            "created_at": msg.created_at.isoformat(),
        }
