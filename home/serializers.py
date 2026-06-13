from rest_framework import serializers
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


class HeroSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroSection
        fields = "__all__"


class PhilosophySectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PhilosophySection
        fields = "__all__"


class OurValuesSerializer(serializers.ModelSerializer):
    class Meta:
        model = OurValues
        fields = "__all__"


class OurDifferentiatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = OurDifferentiator
        fields = "__all__"


class RegionServedSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegionServed
        fields = "__all__"

class SafetySectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SafetySection
        fields = "__all__"


class SafetyFrameworkSerializer(serializers.ModelSerializer):
    class Meta:
        model = SafetyFramework
        fields = "__all__"

class WhyChooseEmphoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = WhyChooseEmphoria
        fields = "__all__"