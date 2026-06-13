from rest_framework import serializers
from .models import Testimonial

class TestimonialSerializer(serializers.ModelSerializer):
    service_provided = serializers.CharField(
        source="service_provided.title",
        read_only=True
    )

    class Meta:
        model = Testimonial
        fields = "__all__"