from rest_framework import generics
from .models import Client
from .serializers import ClientSerializer


class ClientListView(generics.ListAPIView):
    serializer_class = ClientSerializer
    queryset = Client.objects.all().order_by("id")