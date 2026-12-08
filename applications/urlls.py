from django.urls import path

from .views import MyApplicationsView

app_name = "applications"

urlpatterns = [
    path(
        "mine/",
        MyApplicationsView.as_view(),
        name="my_applications",
    ),
]