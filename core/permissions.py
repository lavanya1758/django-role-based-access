from rest_framework.permissions import BasePermission

class MenuPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False  # block anonymous users
        return request.user.role in ["Admin", "Manager"]

class OrderPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        return request.user.role in ["Admin", "Manager", "Waiter"]

class PaymentPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        return request.user.role in ["Admin", "Cashier"]
