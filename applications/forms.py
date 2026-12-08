from django import forms

from .models import Application


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["cover_letter"]
        labels = {
            "cover_letter": "Cover letter (optional)",
        }
        widgets = {
            "cover_letter": forms.Textarea(attrs={"rows": 6}),
        }


class ApplicationStatusForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["status"]