from django.urls import path
from . import views

urlpatterns = [
    path('', views.application_list, name='application_list'),
    path('add/', views.application_add, name='application_add'),
    path('edit/<int:pk>/', views.application_edit, name='application_edit'),
    path('toggle/<int:pk>/', views.application_toggle_status, name='application_toggle_status'),
]