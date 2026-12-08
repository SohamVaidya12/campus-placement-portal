from rest_framework import serializers

from .models import Company, Opportunity


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = [
            "id",
            "name",
            "location",
            "website",
            "description",
        ]


class OpportunitySerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)

    class Meta:
        model = Opportunity
        fields = [
            "id",
            "title",
            "company",
            "opportunity_type",
            "location",
            "description",
            "application_deadline",
            "created_at",
        ]