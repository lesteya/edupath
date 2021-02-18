from django.urls import path

from .views import CertificateIssueView, CertificateVerifyView

urlpatterns = [
    path("issue/<slug:course_slug>/", CertificateIssueView.as_view(), name="cert-issue"),
    path("verify/<str:serial_number>/", CertificateVerifyView.as_view(), name="cert-verify"),
]
