
from django.contrib import admin

from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "opportunity",
        "status",
        "applied_at",
    )
    list_filter = ("status",)
    search_fields = (
        "student__username",
        "student__email",
        "opportunity__title",
        "opportunity__company__name",
    )
    list_select_related = (
        "student",
        "opportunity",
        "opportunity__company",
    )
    readonly_fields = ("applied_at",)

# Register your models here.
