from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from inventory.models import Item, StockTransaction
from requests.models import ItemRequest
from django.db.models import F

@login_required
def stock_report(request):
    items = Item.objects.select_related('category').order_by('name')
    return render(request, 'reports/stock_report.html', {'items': items})


@login_required
def dashboard(request):
    total_items = Item.objects.count()
    low_stock_items = Item.objects.filter(quantity__lte=F('reorder_level')).count()
    pending_requests = ItemRequest.objects.filter(status='Pending').count()
    # Monthly usage: sum of OUT transactions in the past 30 days
    from django.utils import timezone
    from datetime import timedelta
    since = timezone.now() - timedelta(days=30)
    monthly_usage = StockTransaction.objects.filter(transaction_type='OUT', timestamp__gte=since).aggregate(total=models.Sum('quantity'))['total'] or 0
    context = {
        'total_items': total_items,
        'low_stock_items': low_stock_items,
        'pending_requests': pending_requests,
        'monthly_usage': monthly_usage,
    }
    return render(request, 'dashboard.html', context)

@login_required
def low_stock_report(request):
    items = Item.objects.filter(quantity__lte=F('reorder_level')).order_by('name')
    return render(request, 'reports/low_stock_report.html', {'items': items})

@login_required
def request_report(request):
    requests_list = ItemRequest.objects.select_related('employee', 'item').order_by('-request_date')
    return render(request, 'reports/request_report.html', {'requests_list': requests_list})

@login_required
def transaction_history(request):
    transactions = StockTransaction.objects.select_related('item', 'performed_by').order_by('-timestamp')
    return render(request, 'reports/transaction_history.html', {'transactions': transactions})
