from django.core.exceptions import PermissionDenied


class RoleRequiredMixin:
    """Simple mixin to require a user to belong to one of the given groups (roles).

    Usage:
        class MyView(RoleRequiredMixin, View):
            required_roles = ['Admin', 'Storekeeper']

    It raises PermissionDenied when the condition fails.
    """

    required_roles = None  # list or tuple of group names

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            raise PermissionDenied

        if not self.required_roles:
            return super().dispatch(request, *args, **kwargs)

        user_groups = {g.name for g in request.user.groups.all()}
        if not user_groups.intersection(set(self.required_roles)):
            raise PermissionDenied

        return super().dispatch(request, *args, **kwargs)
