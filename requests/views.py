from django.views.generic import ListView, CreateView
from django.contrib.auth.decorators import login_required, permission_required
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from .models import ItemRequest
from .forms import ItemRequestForm

@method_decorator(login_required, name='dispatch')
class ItemRequestListView(ListView):
    model = ItemRequest
    template_name = 'requests/itemrequest_list.html'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset().select_related('employee', 'item')
        user = self.request.user
        # Employees see only their own requests; staff/groups see all
        if user.is_superuser or user.groups.filter(name__in=['Admin', 'Storekeeper']).exists() or user.has_perm('requests.view_itemrequest'):
            return qs.order_by('-request_date')
        return qs.filter(employee=user).order_by('-request_date')


@method_decorator(login_required, name='dispatch')
class ItemRequestCreateView(CreateView):
    model = ItemRequest
    form_class = ItemRequestForm
    template_name = 'requests/itemrequest_form.html'
    success_url = reverse_lazy('requests:item-request-list')

    def form_valid(self, form):
        form.instance.employee = self.request.user
        return super().form_valid(form)


# Example CBV using built-in PermissionRequiredMixin (shows RBAC in class-based views)
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views import View
from django.http import HttpResponse


class RequestApprovalExampleView(PermissionRequiredMixin, View):
    permission_required = 'requests.approve_request'

    def get(self, request, *args, **kwargs):
        return HttpResponse('You have approve_request permission.')


from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone
from inventory.models import StockTransaction


@login_required
@permission_required('requests.approve_request', raise_exception=True)
def approve_request(request, pk):
    req = get_object_or_404(ItemRequest, pk=pk)
    if req.status != 'Pending':
        messages.warning(request, 'Request has already been processed.')
        return redirect('requests:item-request-list')

    # validate stock
    if req.item.quantity < req.quantity:
        messages.error(request, 'Insufficient stock to approve this request.')
        return redirect('requests:item-request-list')

    # deduct stock via StockTransaction
    StockTransaction.objects.create(
        item=req.item,
        transaction_type='OUT',
        quantity=req.quantity,
        performed_by=request.user,
    )

    req.status = 'Approved'
    req.approved_by = request.user
    req.decision_date = timezone.now()
    req.save()
    messages.success(request, 'Request approved and stock updated.')
    return redirect('requests:item-request-list')


@login_required
@permission_required('requests.approve_request', raise_exception=True)
def reject_request(request, pk):
    req = get_object_or_404(ItemRequest, pk=pk)
    if req.status != 'Pending':
        messages.warning(request, 'Request has already been processed.')
        return redirect('requests:item-request-list')

    req.status = 'Rejected'
    req.approved_by = request.user
    req.decision_date = timezone.now()
    req.save()
    messages.info(request, 'Request rejected.')
    return redirect('requests:item-request-list')
