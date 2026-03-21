from django.core.exceptions import PermissionDenied
from django.contrib import messages
from django.shortcuts import redirect


class PermissionHandlerMiddleware:
    """
    Catches PermissionDenied exceptions raised anywhere in the view layer and
    handles them gracefully:
      - Unauthenticated users  → redirected to the login page.
      - Authenticated users    → shown an error message and sent back to the
                                 previous page (or the dashboard as fallback).

    This replaces the default Django 403 error page with a user-friendly flow.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_exception(self, request, exception):
        if not isinstance(exception, PermissionDenied):
            return None

        if not request.user.is_authenticated:
            return redirect('users:login')

        messages.error(
            request,
            'You do not have permission to perform this action.',
        )
        # Go back where the user came from, or fall back to the dashboard.
        referer = request.META.get('HTTP_REFERER')
        if referer:
            return redirect(referer)
        return redirect('dashboard')
