from django.urls import path

from .views import RoomHistoryView

urlpatterns = [
    path("rooms/<slug:course_slug>/history/", RoomHistoryView.as_view(), name="room-history"),
]
