from django.apps import apps
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.contrib.auth.models import Group, Permission



# RBAC: Default groups/roles for Stationery System
DEFAULT_ROLES = {
    'Manager': {
        'permissions': [
            # inventory
            'add_supplier', 'change_supplier', 'delete_supplier', 'view_supplier',
            'add_item', 'change_item', 'delete_item', 'view_item',
            'add_category', 'change_category', 'delete_category', 'view_category',
            # requests
            'approve_request', 'view_itemrequest', 'change_itemrequest',
            # reports
            'view_stocktransaction',
        ]
    },
    'Employee': {
        'permissions': [
            'add_itemrequest', 'view_itemrequest',
        ]
    },
    'Supplier': {
        'permissions': [
            'view_item',
        ]
    }
}


@receiver(post_migrate)
def create_default_roles(sender, **kwargs):
    """Create default Groups (roles) and assign permissions.

    - Admin: all permissions
    - Storekeeper / Employee: limited permissions defined in DEFAULT_ROLES

    This runs after migrations so model permissions already exist.
    """
    # only run once after migrating our project apps (avoid running for each app)
    if sender.name not in ('core', 'users', 'inventory', 'requests', 'reports'):
        return

    PermissionModel = apps.get_model('auth', 'Permission')

    for role_name, config in DEFAULT_ROLES.items():
        group, created = Group.objects.get_or_create(name=role_name)
        if config.get('all_permissions'):
            perms = PermissionModel.objects.all()
            group.permissions.set(perms)
            continue

        perm_codenames = config.get('permissions', [])
        perms = []
        for codename in perm_codenames:
            # try to find permission across installed apps
            try:
                perm = PermissionModel.objects.get(codename=codename)
            except PermissionModel.DoesNotExist:
                # try qualified lookup like 'inventory.add_item' (split)
                # but codename should be unique per model, so we'll skip missing
                continue
            perms.append(perm)
        if perms:
            group.permissions.set(perms)
        else:
            group.permissions.clear()
