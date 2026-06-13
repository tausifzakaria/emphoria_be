from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import (
    HeroSection,
    PhilosophySection,
    OurValues,
    OurDifferentiator,
    RegionServed,
    SafetySection,
    SafetyFramework,
    WhyChooseEmphoria
)

from .serializers import (
    HeroSectionSerializer,
    PhilosophySectionSerializer,
    OurValuesSerializer,
    OurDifferentiatorSerializer,
    RegionServedSerializer,
    SafetySectionSerializer,
    SafetyFrameworkSerializer,
    WhyChooseEmphoriaSerializer
)


class HeroSectionView(APIView):
    def get(self, request):
        hero = HeroSection.objects.first()

        if not hero:
            return Response({})

        serializer = HeroSectionSerializer(hero)
        return Response(serializer.data)

class PhilosophySectionView(APIView):
    def get(self, request):
        philosophy = PhilosophySection.objects.first()

        if not philosophy:
            return Response({})

        serializer = PhilosophySectionSerializer(philosophy)
        return Response(serializer.data)


class OurValuesListView(generics.ListAPIView):
    queryset = OurValues.objects.all()
    serializer_class = OurValuesSerializer


class OurDifferentiatorListView(generics.ListAPIView):
    queryset = OurDifferentiator.objects.all().order_by('step')
    serializer_class = OurDifferentiatorSerializer


class RegionServedListView(generics.ListAPIView):
    queryset = RegionServed.objects.all()
    serializer_class = RegionServedSerializer


class SafetySectionView(APIView):
    def get(self, request):
        obj = SafetySection.objects.first()

        if not obj:
            return Response({})

        serializer = SafetySectionSerializer(obj)
        return Response(serializer.data)


class SafetyFrameworkView(APIView):
    def get(self, request):
        queryset = SafetyFramework.objects.all()

        serializer = SafetyFrameworkSerializer(
            queryset,
            many=True
        )

        return Response(serializer.data)

class WhyChooseEmphoriaView(APIView):
    def get(self, request):
        data = WhyChooseEmphoria.objects.first()

        if not data:
            return Response({})

        serializer = WhyChooseEmphoriaSerializer(data)
        return Response(serializer.data)