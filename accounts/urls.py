from django.contrib.auth import views as auth_views
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from .api import TokenLogoutView

app_name = "accounts"

urlpatterns = [
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html",
        ),
        name="login",
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout",
    ),
    path(
        "api/token/",
        obtain_auth_token,
        name="api_token",
    ),
    path(
        "api/logout/",
        TokenLogoutView.as_view(),
        name="api_logout",
    ),
]