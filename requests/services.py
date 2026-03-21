from django.db import transaction
from django.core.exceptions import PermissionDenied, ValidationError
from django.utils import timezone
from django.contrib.auth.models import Group
from .models import ItemRequest, ApprovalStep, RequestApprovalLog

class ApprovalWorkflowService:
    @staticmethod
    @transaction.atomic
    def approve_request(user, item_request: ItemRequest, comments=None):
        # Only allow if user is in the group for the current step
        step = item_request.current_step
        if not step:
            raise ValidationError("No active approval step.")
        if not (user.groups.filter(id=step.group_id).exists() or step.users.filter(id=user.id).exists()):
            raise PermissionDenied("You are not authorized to approve this step.")
        # Prevent skipping steps
        if item_request.status != 'Pending' and item_request.status != 'In Progress':
            raise ValidationError("Request is not pending approval.")
        # Log approval
        RequestApprovalLog.objects.create(
            item_request=item_request,
            step=step,
            approved_by=user,
            action='Approved',
            comments=comments or '',
        )
        # Move to next step or finalize
        next_step = ApprovalStep.objects.filter(flow=item_request.approval_flow, step_order=step.step_order+1).first()
        if next_step:
            item_request.current_step = next_step
            item_request.status = 'In Progress'
        else:
            item_request.status = 'Approved'
            item_request.decision_date = timezone.now()
            # Deduct stock (ensure no negative stock)
            item = item_request.item
            if item.quantity < item_request.quantity:
                raise ValidationError("Insufficient stock.")
            item.quantity -= item_request.quantity
            item.save()
        item_request.save()

    @staticmethod
    @transaction.atomic
    def reject_request(user, item_request: ItemRequest, comments=None):
        step = item_request.current_step
        if not step:
            raise ValidationError("No active approval step.")
        if not (user.groups.filter(id=step.group_id).exists() or step.users.filter(id=user.id).exists()):
            raise PermissionDenied("You are not authorized to reject this step.")
        if item_request.status != 'Pending' and item_request.status != 'In Progress':
            raise ValidationError("Request is not pending approval.")
        RequestApprovalLog.objects.create(
            item_request=item_request,
            step=step,
            approved_by=user,
            action='Rejected',
            comments=comments or '',
        )
        item_request.status = 'Rejected'
        item_request.decision_date = timezone.now()
        item_request.save()
