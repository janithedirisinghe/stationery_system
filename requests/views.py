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

@method_decorator(login_required, name='dispatch')
class ItemRequestCreateView(CreateView):
    model = ItemRequest
    form_class = ItemRequestForm
    template_name = 'requests/itemrequest_form.html'
    success_url = reverse_lazy('requests:item-request-list')

    def form_valid(self, form):
        form.instance.employee = self.request.user
        return super().form_valid(form)
