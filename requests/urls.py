from django.urls import path
from .views import (
    ItemRequestListView,
    ItemRequestCreateView,
    approve_request,
    reject_request,
)

app_name = 'requests'

urlpatterns = [
    path('', ItemRequestListView.as_view(), name='item-request-list'),
    path('add/', ItemRequestCreateView.as_view(), name='item-request-add'),
    path('<int:pk>/approve/', approve_request, name='item-request-approve'),
    path('<int:pk>/reject/', reject_request, name='item-request-reject'),
]
