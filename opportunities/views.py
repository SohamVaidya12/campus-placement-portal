from django.db.models import Q
from django.utils import timezone
from django.views.generic import DetailView, ListView

from .models import Opportunity


class OpportunityListView(ListView):
    model = Opportunity
    template_name = "opportunities/opportunity_list.html"
    context_object_name = "opportunities"
    paginate_by = 6

    def get_queryset(self):
        saved_filters = self.request.session.get(
            "opportunity_filters",
            {"q": "", "type": ""},
        )

        self.search_query = self.request.GET.get(
            "q",
            saved_filters.get("q", ""),
        ).strip()

        self.selected_type = self.request.GET.get(
            "type",
            saved_filters.get("type", ""),
        )

        if self.selected_type not in Opportunity.Type.values:
            self.selected_type = ""

        current_filters = {
            "q": self.search_query,
            "type": self.selected_type,
        }

        if current_filters != saved_filters:
            self.request.session["opportunity_filters"] = current_filters

        queryset = Opportunity.objects.filter(
            is_active=True,
            application_deadline__gte=timezone.localdate(),
        ).select_related("company")

        if self.search_query:
            queryset = queryset.filter(
                Q(title__icontains=self.search_query)
                | Q(company__name__icontains=self.search_query)
                | Q(location__icontains=self.search_query)
            )

        if self.selected_type:
            queryset = queryset.filter(
                opportunity_type=self.selected_type,
            )

        return queryset.order_by("-created_at", "-pk")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_query"] = self.search_query
        context["selected_type"] = self.selected_type
        context["opportunity_types"] = Opportunity.Type.choices
        return context


class OpportunityDetailView(DetailView):
    model = Opportunity
    template_name = "opportunities/opportunity_detail.html"
    context_object_name = "opportunity"

    def get_queryset(self):
        return Opportunity.objects.filter(
            is_active=True,
            application_deadline__gte=timezone.localdate(),
        ).select_related("company")
# Create your views here.
