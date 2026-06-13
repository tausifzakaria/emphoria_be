from rest_framework import generics

from .models import Projects
from .serializers import ProjectsSerializer


class ProjectsListView(generics.ListAPIView):
    serializer_class = ProjectsSerializer

    queryset = (
        Projects.objects
        .select_related('service_provide')
        .all()
        .order_by('-services_provided_year')
    )