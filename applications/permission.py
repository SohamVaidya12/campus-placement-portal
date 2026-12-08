from rest_framework.permissions import BasePermission

from accounts.models import Profile


class IsStudent(BasePermission):
    message = "A Student account is required to access this API."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and Profile.objects.filter(
                user=request.user,
                role=Profile.Role.STUDENT,
            ).exists()
        )