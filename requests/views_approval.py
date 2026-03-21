from django.contrib.auth.mixins import PermissionRequiredMixin, LoginRequiredMixin
from django.views.generic import DetailView, View
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import ItemRequest
from .services import ApprovalWorkflowService

class ItemRequestApprovalView(LoginRequiredMixin, PermissionRequiredMixin, View):
    permission_required = 'requests.approve_request'
    raise_exception = True

    def post(self, request, pk):
        item_request = get_object_or_404(ItemRequest, pk=pk)
        action = request.POST.get('action')
        comments = request.POST.get('comments', '')
        try:
            if action == 'approve':
                ApprovalWorkflowService.approve_request(request.user, item_request, comments)
                messages.success(request, 'Request approved.')
            elif action == 'reject':
                ApprovalWorkflowService.reject_request(request.user, item_request, comments)
                messages.success(request, 'Request rejected.')
            else:
                messages.error(request, 'Invalid action.')
        except Exception as e:
            messages.error(request, str(e))
        return redirect('requests:item-request-list')
