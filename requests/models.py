from django.db import models
from django.contrib.auth.models import User, Group
from inventory.models import Item

# --- Workflow Models ---
class RequestType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.name

class ApprovalFlow(models.Model):
    request_type = models.OneToOneField('RequestType', on_delete=models.CASCADE, related_name='approval_flow')
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return f"{self.name} ({self.request_type.name})"

class ApprovalStep(models.Model):
    flow = models.ForeignKey('ApprovalFlow', on_delete=models.CASCADE, related_name='steps')
    step_order = models.PositiveIntegerField()
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='approval_steps')
    users = models.ManyToManyField(User, blank=True, related_name='approval_steps')
    name = models.CharField(max_length=100, blank=True)
    class Meta:
        unique_together = ('flow', 'step_order')
        ordering = ['flow', 'step_order']
    def __str__(self):
        return f"{self.flow.name} - Step {self.step_order} ({self.group.name})"

class ItemRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('In Progress', 'In Progress'),
    ]
    employee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requests')
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    request_type = models.ForeignKey('RequestType', on_delete=models.PROTECT, related_name='requests')
    approval_flow = models.ForeignKey('ApprovalFlow', on_delete=models.PROTECT, related_name='requests')
    current_step = models.ForeignKey('ApprovalStep', on_delete=models.SET_NULL, null=True, blank=True, related_name='current_requests')
    request_date = models.DateTimeField(auto_now_add=True)
    decision_date = models.DateTimeField(null=True, blank=True)
    class Meta:
        permissions = [
            ("approve_request", "Can approve item requests"),
        ]
    def __str__(self):
        return f"{self.employee.username} - {self.item.name} - {self.status}"

class RequestApprovalLog(models.Model):
    item_request = models.ForeignKey(ItemRequest, on_delete=models.CASCADE, related_name='approval_logs')
    step = models.ForeignKey(ApprovalStep, on_delete=models.CASCADE)
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=10, choices=[('Approved', 'Approved'), ('Rejected', 'Rejected')])
    timestamp = models.DateTimeField(auto_now_add=True)
    comments = models.TextField(blank=True)