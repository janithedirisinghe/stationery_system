from django.urls import path
from .views import ItemListView, ItemCreateView, ItemUpdateView, ItemDeleteView

app_name = 'inventory'

urlpatterns = [
    path('items/', ItemListView.as_view(), name='item-list'),
    path('items/add/', ItemCreateView.as_view(), name='item-add'),
    path('items/<int:pk>/edit/', ItemUpdateView.as_view(), name='item-edit'),
    path('items/<int:pk>/delete/', ItemDeleteView.as_view(), name='item-delete'),
]
