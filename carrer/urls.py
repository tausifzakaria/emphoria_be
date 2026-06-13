from django.urls import path
from .views import (
    JobListingAPIView,
    ApplicationCreateAPIView,
)

urlpatterns = [
    path(
        "jobs/",
        JobListingAPIView.as_view(),
        name="job-listing"
    ),

    path(
        "apply-job/",
        ApplicationCreateAPIView.as_view(),
        name="apply-job"
    ),
]