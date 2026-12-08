from django.urls import path

from .api import OpportunityViewSet
from .views import OpportunityDetailView, OpportunityListView

app_name = "opportunities"

urlpatterns = [
    path(
        "",
        OpportunityListView.as_view(),
        name="opportunity_list",
    ),
    path(
        "api/",
        OpportunityViewSet.as_view({"get": "list"}),
        name="api_list",
    ),
    path(
        "api/<int:pk>/",
        OpportunityViewSet.as_view({"get": "retrieve"}),
        name="api_detail",
    ),
    path(
        "<int:pk>/",
        OpportunityDetailView.as_view(),
        name="opportunity_detail",
    ),
]