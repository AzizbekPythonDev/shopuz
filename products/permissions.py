from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsProductOwnerOrReadOnly(BasePermission):

    def has_object_permission(self, request, view, obj):

        # GET, HEAD, OPTIONS hammaga ruxsat
        if request.method in SAFE_METHODS:
            return True

        # O'zgartirish va o'chirish faqat egasiga mumkin
        return obj.created_by == request.user