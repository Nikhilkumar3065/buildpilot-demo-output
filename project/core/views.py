from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render

def staff_required(view_func):
    """Decorator for views that checks that the user is logged in and is staff."""
    return user_passes_test(lambda u: u.is_authenticated and u.is_active and u.is_staff)(view_func)

@staff_required
def dashboard_view(request):
    """Main application dashboard view, restricted to logged-in staff users."""
    return render(request, 'core/dashboard.html', {})
