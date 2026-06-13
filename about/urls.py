from django.urls import path

from .views import (
    AboutUsView,
    OurMissionView,
    OurVisionView,
)

urlpatterns = [
    path(
        "about-us/",
        AboutUsView.as_view(),
        name="about-us",
    ),

    path(
        "our-mission/",
        OurMissionView.as_view(),
        name="our-mission",
    ),

    path(
        "our-vision/",
        OurVisionView.as_view(),
        name="our-vision",
    ),
]