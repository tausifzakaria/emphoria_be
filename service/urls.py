from django.urls import path
from .views import OurCapabilitiesListView

urlpatterns = [
    path(
        "our-capabilities/",
        OurCapabilitiesListView.as_view(),
        name="our-capabilities"
    ),
]