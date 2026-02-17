from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def stock_report(request):
    # Placeholder for stock report logic
    return render(request, 'reports/stock_report.html')

@login_required
def low_stock_report(request):
    # Placeholder for low stock report logic
    return render(request, 'reports/low_stock_report.html')

@login_required
def request_report(request):
    # Placeholder for request report logic
    return render(request, 'reports/request_report.html')

@login_required
def transaction_history(request):
    # Placeholder for transaction history logic
    return render(request, 'reports/transaction_history.html')
