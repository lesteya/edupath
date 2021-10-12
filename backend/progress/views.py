from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from courses.models import Course
from .analytics import get_course_funnel, get_student_summary


class StudentSummaryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        return Response(get_student_summary(request.user))


class CourseFunnelView(APIView):
    permission_classes = [permissions.IsAuthenticated]
