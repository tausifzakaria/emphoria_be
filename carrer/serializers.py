from rest_framework import serializers
from .models import JobListing, Application


class JobListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobListing
        fields = "__all__"


class ApplicationSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(
        source="job_listing.title",
        read_only=True
    )

    class Meta:
        model = Application
        fields = "__all__"