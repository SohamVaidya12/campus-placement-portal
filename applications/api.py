from rest_framework.authentication import (
    SessionAuthentication,
    TokenAuthentication,
)
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import Application
from .permissions import IsStudent
from .serializers import ApplicationSerializer


class ApplicationPagination(PageNumberPagination):
    page_size = 6


class MyApplicationViewSet(ReadOnlyModelViewSet):
    serializer_class = ApplicationSerializer

    authentication_classes = [
        TokenAuthentication,
        SessionAuthentication,
    ]

    permission_classes = [
        IsAuthenticated,
        IsStudent,
    ]

    pagination_class = ApplicationPagination

    def get_queryset(self):
        return (
            Application.objects.filter(student=self.request.user)
            .select_related("opportunity__company")
            .order_by("-applied_at", "-pk")
        )