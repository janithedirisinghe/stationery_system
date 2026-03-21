from django import forms
from .models import ItemRequest

class ItemRequestForm(forms.ModelForm):
    class Meta:
        model = ItemRequest
        fields = ['item', 'quantity', 'request_type', 'approval_flow']
