from django.urls import path
from .views import (
    HeroSectionView,
    PhilosophySectionView,
    OurValuesListView,
    OurDifferentiatorListView,
    RegionServedListView,
    SafetySectionView,
    SafetyFrameworkView,
    WhyChooseEmphoriaView,
)
urlpatterns = [
    path('hero-section/', HeroSectionView.as_view(), name='hero-section'),
    path('philosophy-section/', PhilosophySectionView.as_view(), name='philosophy-section'),
    path('our-values/', OurValuesListView.as_view(), name='our-values'),
    path('our-differentiators/', OurDifferentiatorListView.as_view(), name='our-differentiators'),
    path('regions-served/', RegionServedListView.as_view(), name='regions-served'),
    path("safety-section/",SafetySectionView.as_view(),name="safety-section"),
    path("safety-framework/",SafetyFrameworkView.as_view(),name="safety-framework"),
    path('why-choose-emphoria/', WhyChooseEmphoriaView.as_view(), name='why-choose-emphoria'),
]