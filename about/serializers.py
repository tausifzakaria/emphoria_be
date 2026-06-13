from rest_framework import serializers
from .models import AboutUs, OurMission, OurVision


class AboutUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutUs
        fields = "__all__"


class OurMissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = OurMission
        fields = "__all__"


class OurVisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = OurVision
        fields = "__all__"