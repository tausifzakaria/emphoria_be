from django.urls import path
from .views import RandomTestimonialAPIView

urlpatterns = [
    path(
        'testimonials/',
        RandomTestimonialAPIView.as_view(),
        name='random-testimonials'
    ),
]