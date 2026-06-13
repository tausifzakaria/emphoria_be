from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import JobListing
from .serializers import (
    JobListingSerializer,
    ApplicationSerializer
)


class JobListingAPIView(APIView):

    def get(self, request):
        jobs = JobListing.objects.all().order_by("-id")
        serializer = JobListingSerializer(jobs, many=True)

        return Response(serializer.data)


class ApplicationCreateAPIView(APIView):

    def post(self, request):
        serializer = ApplicationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "success": True,
                    "message": "Application submitted successfully."
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )