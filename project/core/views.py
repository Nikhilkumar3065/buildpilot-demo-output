from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render
from .models import Client, Project

def staff_required(view_func):
    decorated_view_func = login_required(user_passes_test(lambda u: u.is_active and u.is_staff)(view_func))
    return decorated_view_func

@staff_required
def dashboard_view(request):
    clients_count = Client.objects.count()
    projects_count = Project.objects.count()
    projects = Project.objects.all()[:10]
    return render(request, 'core/dashboard.html', {
        'clients_count': clients_count,
        'projects_count': projects_count,
        'projects': projects,
    })

@staff_required
def client_list_view(request):
    clients = Client.objects.all()
    return render(request, 'core/client_list.html', {'clients': clients})

@staff_required
def project_list_view(request):
    projects = Project.objects.all()
    return render(request, 'core/project_list.html', {'projects': projects})
