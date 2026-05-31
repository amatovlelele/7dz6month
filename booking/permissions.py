from rest_framework import permissions

class IsAdminOrWaiterOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method == 'DELETE':
            return request.user.role in ['admin', 'waiter']
        
        return True