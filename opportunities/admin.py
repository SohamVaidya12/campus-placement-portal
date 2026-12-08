from django.contrib import admin

from .models import Company, Opportunity


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "website")
    search_fields = ("name", "location")


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "company",
        "opportunity_type",
        "location",
        "application_deadline",
        "is_active",
    )
    list_filter = ("opportunity_type", "is_active")
    search_fields = ("title", "company__name", "location")
    list_select_related = ("company",)
