from rest_framework.permissions import BasePermission

class IsEditor(BasePermission):
    """
    Grants access only if user has the 'Editor' role.
    """

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated
                    and getattr(request.user, 'role', '') == 'Editor')
