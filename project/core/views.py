from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required


def login_view(request):
    """Handle user login using Django's built-in AuthenticationForm."""
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('core:dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})


def logout_view(request):
    """Log the user out and redirect to the login page."""
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    """Management dashboard view accessible only to authenticated users."""
    return render(request, 'core/dashboard.html')


@login_required
def management_view(request):
    """Management view accessible only to authenticated users."""
    return render(request, 'core/dashboard.html')
