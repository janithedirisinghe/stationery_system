from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth.models import User

# If User is already registered in the admin site, augment the existing admin
# instance instead of unregistering/re-registering (prevents AlreadyRegistered errors).
_existing = admin.site._registry.get(User)
if _existing is not None:
    # update display and filters to ensure groups & permissions are visible
    try:
        _existing.list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
        _existing.list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
        _existing.filter_horizontal = ('groups', 'user_permissions')
    except Exception:
        pass
else:

    @admin.register(User)
    class UserAdmin(DjangoUserAdmin):
        """Extend default UserAdmin to make role (Group) assignment more visible."""
        list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
        list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
        filter_horizontal = ('groups', 'user_permissions')

