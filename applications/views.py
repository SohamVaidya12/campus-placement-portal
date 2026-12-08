from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import FormView, ListView, UpdateView

from accounts.models import Profile
from opportunities.models import Opportunity

from .forms import ApplicationForm, ApplicationStatusForm
from .models import Application


class StudentRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return Profile.objects.filter(
            user=self.request.user,
            role=Profile.Role.STUDENT,
        ).exists()


class MyApplicationsView(StudentRequiredMixin, ListView):
    model = Application
    template_name = "applications/my_applications.html"
    context_object_name = "applications"
    paginate_by = 6

    def get_queryset(self):
        return (
            Application.objects.filter(student=self.request.user)
            .select_related("opportunity__company")
            .order_by("-applied_at", "-pk")
        )


class ApplyView(StudentRequiredMixin, FormView):
    template_name = "applications/application_form.html"
    form_class = ApplicationForm
    success_url = reverse_lazy("applications:my_applications")

    def get_opportunity(self):
        return get_object_or_404(
            Opportunity.objects.select_related("company"),
            pk=self.kwargs["pk"],
            is_active=True,
            application_deadline__gte=timezone.localdate(),
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        opportunity = self.get_opportunity()

        context["opportunity"] = opportunity
        context["already_applied"] = Application.objects.filter(
            student=self.request.user,
            opportunity=opportunity,
        ).exists()

        return context

    def form_valid(self, form):
        opportunity = self.get_opportunity()

        application, created = Application.objects.get_or_create(
            student=self.request.user,
            opportunity=opportunity,
            defaults={
                "cover_letter": form.cleaned_data["cover_letter"],
            },
        )

        if created:
            messages.success(
                self.request,
                f"Your application for "
                f"{application.opportunity.title} has been submitted.",
            )
        else:
            messages.info(
                self.request,
                "You have already applied to this opportunity.",
            )

        return super().form_valid(form)


class CoordinatorApplicationsView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    ListView,
):
    model = Application
    template_name = "applications/coordinator_applications.html"
    context_object_name = "applications"
    paginate_by = 10

    def test_func(self):
        return Profile.objects.filter(
            user=self.request.user,
            role=Profile.Role.COORDINATOR,
        ).exists()

    def get_queryset(self):
        return (
            Application.objects.select_related(
                "student",
                "opportunity__company",
            )
            .order_by("-applied_at", "-pk")
        )


class ApplicationReviewView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    UpdateView,
):
    model = Application
    form_class = ApplicationStatusForm
    template_name = "applications/application_review.html"
    context_object_name = "application"

    def test_func(self):
        return Profile.objects.filter(
            user=self.request.user,
            role=Profile.Role.COORDINATOR,
        ).exists()

    def get_queryset(self):
        return Application.objects.select_related(
            "student",
            "opportunity__company",
        )

    def form_valid(self, form):
        self.object = form.save(commit=False)
        self.object.save(update_fields=["status"])

        messages.success(
            self.request,
            "Application status updated successfully.",
        )

        return redirect("applications:coordinator_applications")