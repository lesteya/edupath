from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path


def healthz(_request):
    return JsonResponse({"status": "ok", "service": "edupath"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz/", healthz),
    path("api/v1/courses/", include("courses.urls")),
    path("api/v1/assessments/", include("assessments.urls")),
    path("api/v1/certificates/", include("certificates.urls")),
    path("api/v1/live/", include("live.urls")),
    path("api/v1/progress/", include("progress.urls")),
    path("api/v1/cohorts/", include("cohorts.urls")),
    path("api/v1/labs/", include("labs.urls")),
    path("api/v1/discussions/", include("discussions.urls")),
]
