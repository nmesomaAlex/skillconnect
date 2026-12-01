from rest_framework.permissions import BasePermission

class IsClient(BasePermission):

    def has_permission(self, request, view):
        return(
            request.user.is_authenticated
            and request.user.role == 'CLIENT')

class IsFreelancer(BasePermission):

    def has_permission(self, request, view):
        return(
            request.user.is_authenticated
            and request.user.role == 'FREELANCER'
        )