from django.urls import path
from .views import dashboard_view, client_list_view, project_list_view

app_name = 'core'

urlpatterns = [
    path('', dashboard_view, name='dashboard'),
    path('clients/', client_list_view, name='client_list'),
    path('projects/', project_list_view, name='project_list'),
]
