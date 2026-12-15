from rest_framework.permissions import BasePermission


class EsStaff(BasePermission):

    message = 'Solo el personal de la tienda puede modificar cómics.'

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )