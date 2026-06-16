from rest_framework.permissions import BasePermission


class IsAdminRole(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.rol == 'admin'


class IsMedicoOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return (request.user.is_authenticated
                and request.user.rol in ('medico', 'admin'))

    def has_object_permission(self, request, view, obj):
        return obj.user_can_access(request.user)


class CanAccessExpediente(BasePermission):
    """Permiso ABAC: verifica acceso al objeto específico."""
    def has_object_permission(self, request, view, obj):
        return obj.user_can_access(request.user)
