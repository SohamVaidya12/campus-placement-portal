from django.urls import path

from .api import MyApplicationViewSet
from .views import (
    ApplicationReviewView,
    ApplyView,
    CoordinatorApplicationsView,
    MyApplicationsView,
)

app_name = "applications"

urlpatterns = [
    path(
        "mine/",
        MyApplicationsView.as_view(),
        name="my_applications",
    ),
    path(
        "apply/<int:pk>/",
        ApplyView.as_view(),
        name="apply",
    ),
    path(
        "coordinator/",
        CoordinatorApplicationsView.as_view(),
        name="coordinator_applications",
    ),
    path(
        "coordinator/<int:pk>/review/",
        ApplicationReviewView.as_view(),
        name="application_review",
    ),
    path(
        "api/mine/",
        MyApplicationViewSet.as_view({"get": "list"}),
        name="my_applications_api",
    ),
    path(
        "api/mine/<int:pk>/",
        MyApplicationViewSet.as_view({"get": "retrieve"}),
        name="my_application_api_detail",
    ),
]