from django.urls import path
from .views import stock_report, low_stock_report, request_report, transaction_history

app_name = 'reports'

urlpatterns = [
    path('stock/', stock_report, name='stock-report'),
    path('low-stock/', low_stock_report, name='low-stock-report'),
    path('requests/', request_report, name='request-report'),
    path('transactions/', transaction_history, name='transaction-history'),
]
