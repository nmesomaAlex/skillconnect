from rest_framework import serializers
from .models import FreelancerProfile


class FreelancerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = FreelancerProfile
        fields = [
            "id",
            "user",
            "bio",
            "skills",
            "hourly_rate",
            "location",
            "portfolio_url",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "user",
            "created_at",
            "updated_at"
        ]