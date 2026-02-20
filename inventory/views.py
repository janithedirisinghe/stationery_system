from django.db.models import Q
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required, permission_required
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from .models import Item, StockTransaction
from .forms import ItemForm, StockTransactionForm

@method_decorator(login_required, name='dispatch')
class ItemListView(ListView):
    model = Item
    template_name = 'inventory/item_list.html'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset().select_related('category', 'supplier')
        q = self.request.GET.get('q')
        category = self.request.GET.get('category')
        if q:
            qs = qs.filter(Q(name__icontains=q) | Q(supplier__name__icontains=q))
        if category:
            qs = qs.filter(category_id=category)
        return qs.order_by('name')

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


# Stock transactions
@method_decorator(login_required, name='dispatch')
@method_decorator(permission_required('inventory.view_stocktransaction', raise_exception=True), name='dispatch')
class StockTransactionListView(ListView):
    model = StockTransaction
    template_name = 'inventory/stocktransaction_list.html'
    paginate_by = 20
    ordering = ['-timestamp']


@method_decorator(login_required, name='dispatch')
@method_decorator(permission_required('inventory.add_stocktransaction', raise_exception=True), name='dispatch')
class StockTransactionCreateView(CreateView):
    model = StockTransaction
    form_class = StockTransactionForm
    template_name = 'inventory/stocktransaction_form.html'
    success_url = reverse_lazy('inventory:stocktransaction-list')

    def form_valid(self, form):
        # prevent negative stock for OUT transactions
        transaction_type = form.cleaned_data['transaction_type']
        item = form.cleaned_data['item']
        qty = form.cleaned_data['quantity']
        if transaction_type == 'OUT' and item.quantity < qty:
            form.add_error('quantity', 'Insufficient stock for this operation.')
            return self.form_invalid(form)
        return super().form_valid(form)
