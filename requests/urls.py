from django.urls import path
from .views import ItemRequestListView, ItemRequestCreateView

app_name = 'requests'

urlpatterns = [
    path('requests/', ItemRequestListView.as_view(), name='item-request-list'),
    path('requests/add/', ItemRequestCreateView.as_view(), name='item-request-add'),
]
