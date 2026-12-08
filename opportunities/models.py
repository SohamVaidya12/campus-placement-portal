
from django.db import models


class Company(models.Model):
    name = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "companies"
        ordering = ["name", "pk"]

    def __str__(self):
        return self.name


class Opportunity(models.Model):
    class Type(models.TextChoices):
        JOB = "job", "Job"
        INTERNSHIP = "internship", "Internship"

    company = models.ForeignKey(
        Company,
        on_delete=models.PROTECT,
        related_name="opportunities",
    )

    title = models.CharField(max_length=200)

    opportunity_type = models.CharField(
        max_length=20,
        choices=Type.choices,
    )

    location = models.CharField(max_length=150)
    description = models.TextField()
    application_deadline = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "opportunities"
        ordering = ["-created_at", "-pk"]

    def __str__(self):
        return f"{self.title} - {self.company.name}"