def sidebar_nav(request):
    """
    Context processor that injects `sidebar_nav` into every template.

    Each entry in the list is a section dict:
        {
            'label': str,
            'icon':  bootstrap-icons class,
            'children': [
                {'label': str, 'url_name': str, 'icon': str},
                ...
            ]
        }

    Links are only included when the current user actually holds the
    required permission, so the sidebar automatically reflects what the
    user is allowed to do.
    """
    if not request.user.is_authenticated:
        return {'sidebar_nav': []}

    user = request.user
    is_admin = user.is_superuser
    nav = []

    # ── Dashboard ─────────────────────────────────────────────────────────────
    nav.append({
        'label': 'Dashboard',
        'icon': 'bi-speedometer2',
        'url_name': 'dashboard',
        'children': [],
    })

    # ── Inventory ─────────────────────────────────────────────────────────────
    inventory_children = []
    if is_admin or user.has_perm('inventory.view_item'):
        inventory_children.append({
            'label': 'Items',
            'url_name': 'inventory:item-list',
            'icon': 'bi-list-ul',
        })
    if is_admin or user.has_perm('inventory.add_item'):
        inventory_children.append({
            'label': 'Add Item',
            'url_name': 'inventory:item-add',
            'icon': 'bi-plus-circle',
        })
    if is_admin or user.has_perm('inventory.view_stocktransaction'):
        inventory_children.append({
            'label': 'Transactions',
            'url_name': 'inventory:stocktransaction-list',
            'icon': 'bi-arrow-left-right',
        })
    if is_admin or user.has_perm('inventory.add_stocktransaction'):
        inventory_children.append({
            'label': 'Add Stock',
            'url_name': 'inventory:stocktransaction-add',
            'icon': 'bi-plus-square',
        })
    if inventory_children:
        nav.append({
            'label': 'Inventory',
            'icon': 'bi-box',
            'url_name': None,
            'children': inventory_children,
        })

    # ── Requests ──────────────────────────────────────────────────────────────
    requests_children = []
    if is_admin or user.has_perm('requests.view_itemrequest'):
        requests_children.append({
            'label': 'All Requests',
            'url_name': 'requests:item-request-list',
            'icon': 'bi-list-task',
        })
    if is_admin or user.has_perm('requests.add_itemrequest'):
        requests_children.append({
            'label': 'New Request',
            'url_name': 'requests:item-request-add',
            'icon': 'bi-plus-circle',
        })
    if requests_children:
        nav.append({
            'label': 'Requests',
            'icon': 'bi-list-task',
            'url_name': None,
            'children': requests_children,
        })

    # ── Reports ───────────────────────────────────────────────────────────────
    report_children = []
    if is_admin or user.has_perm('inventory.view_item'):
        report_children.append({
            'label': 'Stock Report',
            'url_name': 'reports:stock-report',
            'icon': 'bi-clipboard-data',
        })
        report_children.append({
            'label': 'Low Stock',
            'url_name': 'reports:low-stock-report',
            'icon': 'bi-exclamation-triangle',
        })
    if is_admin or user.has_perm('requests.view_itemrequest'):
        report_children.append({
            'label': 'Request Report',
            'url_name': 'reports:request-report',
            'icon': 'bi-file-earmark-text',
        })
    if is_admin or user.has_perm('inventory.view_stocktransaction'):
        report_children.append({
            'label': 'Transaction History',
            'url_name': 'reports:transaction-history',
            'icon': 'bi-clock-history',
        })
    if report_children:
        nav.append({
            'label': 'Reports',
            'icon': 'bi-bar-chart',
            'url_name': None,
            'children': report_children,
        })

    return {'sidebar_nav': nav}
