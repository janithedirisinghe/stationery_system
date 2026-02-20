from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

class CustomLoginView(LoginView):
    template_name = 'users/login.html'

class CustomLogoutView(LogoutView):
    next_page = 'users:login'

@login_required
def role_based_redirect(request):
    user = request.user
    if user.groups.filter(name='Admin').exists():
        return redirect('dashboard')
    elif user.groups.filter(name='Storekeeper').exists():
        return redirect('inventory:item-list')
    elif user.groups.filter(name='Employee').exists():
        return redirect('requests:item-request-list')
    else:
        return redirect('users:login')
