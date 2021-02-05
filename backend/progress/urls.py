from django.urls import path

from .views import CourseFunnelView, StudentSummaryView

urlpatterns = [
    path("me/", StudentSummaryView.as_view(), name="student-summary"),
    path("courses/<slug:course_slug>/funnel/", CourseFunnelView.as_view(), name="course-funnel"),
]
