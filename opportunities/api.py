from django.utils import timezone
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import Opportunity
from .serializers import OpportunitySerializer


class OpportunityPagination(PageNumberPagination):
    page_size = 6


class OpportunityViewSet(ReadOnlyModelViewSet):
    serializer_class = OpportunitySerializer
    permission_classes = [AllowAny]
    pagination_class = OpportunityPagination

    def get_queryset(self):
        return (
            Opportunity.objects.filter(
                is_active=True,
                application_deadline__gte=timezone.localdate(),
            )
            .select_related("company")
            .order_by("-created_at", "-pk")
        )