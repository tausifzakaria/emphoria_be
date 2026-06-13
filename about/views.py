from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import AboutUs, OurMission, OurVision
from .serializers import (
    AboutUsSerializer,
    OurMissionSerializer,
    OurVisionSerializer
)


class AboutUsView(APIView):
    def get(self, request):
        obj = AboutUs.objects.first()

        if not obj:
            return Response({}, status=status.HTTP_200_OK)

        serializer = AboutUsSerializer(obj)
        return Response(serializer.data)


class OurMissionView(APIView):
    def get(self, request):
        obj = OurMission.objects.first()

        if not obj:
            return Response({}, status=status.HTTP_200_OK)

        serializer = OurMissionSerializer(obj)
        return Response(serializer.data)


class OurVisionView(APIView):
    def get(self, request):
        obj = OurVision.objects.first()

        if not obj:
            return Response({}, status=status.HTTP_200_OK)

        serializer = OurVisionSerializer(obj)
        return Response(serializer.data)