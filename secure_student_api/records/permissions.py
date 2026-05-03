from rest_framework.permissions import BasePermission

# Part D: Custom Permission Classes

class IsAdminUser(BasePermission):
    """Only users in the 'Admin' group can proceed."""
    message = "Access denied: Admin role required."

    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.groups.filter(name='Admin').exists()
        )


class IsAdminOrFaculty(BasePermission):
    """Users in 'Admin' or 'Faculty' groups can proceed."""
    message = "Access denied: Admin or Faculty role required."

    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.groups.filter(name__in=['Admin', 'Faculty']).exists()
        )


class IsOwnerOrAdminOrFaculty(BasePermission):
    """
    Object-level permission:
    - Admin/Faculty can view any record.
    - Students can only view their own record.
    """
    message = "Access denied: you can only view your own record."

    def has_object_permission(self, request, view, obj):
        if request.user.groups.filter(name__in=['Admin', 'Faculty']).exists():
            return True
        return obj.owner == request.user
