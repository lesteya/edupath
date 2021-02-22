from django.urls import re_path

from .consumers import CourseQAConsumer

websocket_urlpatterns = [
    re_path(r"^ws/courses/(?P<course_slug>[a-zA-Z0-9_-]+)/qa/$", CourseQAConsumer.as_asgi()),
]
