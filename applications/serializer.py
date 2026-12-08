from rest_framework import serializers

from opportunities.serializers import OpportunitySerializer

from .models import Application


class ApplicationSerializer(serializers.ModelSerializer):
    opportunity = OpportunitySerializer(read_only=True)

    class Meta:
        model = Application
        fields = [
            "id",
            "opportunity",
            "cover_letter",
            "status",
            "applied_at",
        ]