from django.urls import path
from .views import (
    ContactCreateAPIView,
    ContactInfoAPIView,
)

urlpatterns = [
    path(
        "contact/",
        ContactCreateAPIView.as_view(),
        name="contact-create"
    ),

    path(
        "contact-info/",
        ContactInfoAPIView.as_view(),
        name="contact-info"
    ),
]