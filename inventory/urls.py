from django.urls import path
from .views import (
    ItemListView,
    ItemCreateView,
    ItemUpdateView,
    ItemDeleteView,
    StockTransactionListView,
    StockTransactionCreateView,
)

app_name = 'inventory'

urlpatterns = [
    path('', ItemListView.as_view(), name='item-list'),
    path('add/', ItemCreateView.as_view(), name='item-add'),
    path('<int:pk>/edit/', ItemUpdateView.as_view(), name='item-edit'),
    path('<int:pk>/delete/', ItemDeleteView.as_view(), name='item-delete'),

    # stock transactions
    path('transactions/', StockTransactionListView.as_view(), name='stocktransaction-list'),
    path('transactions/add/', StockTransactionCreateView.as_view(), name='stocktransaction-add'),
]
