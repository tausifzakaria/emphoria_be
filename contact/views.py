from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Contact, ContactInfo
from .serializers import ContactSerializer, ContactInfoSerializer


class ContactCreateAPIView(APIView):

    def post(self, request):
        serializer = ContactSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "success": True,
                    "message": "Inquiry submitted successfully."
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class ContactInfoAPIView(APIView):

    def get(self, request):
        contact_info = ContactInfo.objects.first()

        if not contact_info:
            return Response(
                {
                    "success": False,
                    "message": "Contact information not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ContactInfoSerializer(contact_info)

        return Response(serializer.data)