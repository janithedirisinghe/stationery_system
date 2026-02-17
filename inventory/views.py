from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required, permission_required
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from .models import Item
from .forms import ItemForm

@method_decorator(login_required, name='dispatch')
class ItemListView(ListView):
    model = Item
    template_name = 'inventory/item_list.html'
    paginate_by = 10

@method_decorator(login_required, name='dispatch')
@method_decorator(permission_required('inventory.add_item', raise_exception=True), name='dispatch')
class ItemCreateView(CreateView):
    model = Item
    form_class = ItemForm
    template_name = 'inventory/item_form.html'
    success_url = reverse_lazy('inventory:item-list')

@method_decorator(login_required, name='dispatch')
@method_decorator(permission_required('inventory.change_item', raise_exception=True), name='dispatch')
class ItemUpdateView(UpdateView):
    model = Item
    form_class = ItemForm
    template_name = 'inventory/item_form.html'
    success_url = reverse_lazy('inventory:item-list')

@method_decorator(login_required, name='dispatch')
@method_decorator(permission_required('inventory.delete_item', raise_exception=True), name='dispatch')
class ItemDeleteView(DeleteView):
    model = Item
    template_name = 'inventory/item_confirm_delete.html'
    success_url = reverse_lazy('inventory:item-list')
