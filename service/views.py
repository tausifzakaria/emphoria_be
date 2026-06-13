from rest_framework import generics

from .models import OurCapabilities
from .serializers import OurCapabilitiesSerializer


class OurCapabilitiesListView(generics.ListAPIView):
    serializer_class = OurCapabilitiesSerializer

    queryset = (
        OurCapabilities.objects
        .prefetch_related(
            "deliverables",
            "records"
        )
        .all()
    )