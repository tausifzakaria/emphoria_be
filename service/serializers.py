from rest_framework import serializers
from .models import (
    OurCapabilities,
    WhatWeDeliver,
    TrackRecord
)


class WhatWeDeliverSerializer(serializers.ModelSerializer):
    class Meta:
        model = WhatWeDeliver
        fields = [
            "id",
            "title"
        ]


class TrackRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrackRecord
        fields = [
            "id",
            "title"
        ]


class OurCapabilitiesSerializer(serializers.ModelSerializer):
    what_we_deliver = WhatWeDeliverSerializer(
        source='deliverables',
        many=True,
        read_only=True
    )

    track_record = TrackRecordSerializer(
        source='records',
        many=True,
        read_only=True
    )

    class Meta:
        model = OurCapabilities
        fields = [
            "id",
            "icon",
            "title",
            "sub_title",
            "small_description",
            "big_description",
            "image",
            "what_we_deliver",
            "track_record",
        ]