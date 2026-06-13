from rest_framework import serializers
from .models import Projects


class ProjectsSerializer(serializers.ModelSerializer):
    service_name = serializers.CharField(
        source='service_provide.title',
        read_only=True
    )

    class Meta:
        model = Projects
        fields = [
            'id',
            'service_name',
            'title',
            'description',
            'image',
            'service_location',
            'services_provided_year',
            'project_cost',
            'challeange_case_study',
            'execution_case_study',
            'results_case_study',
        ]