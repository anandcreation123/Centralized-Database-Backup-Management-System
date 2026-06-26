from django.urls import path
from . import views

urlpatterns = [
    path('', views.config_list, name='config_list'),
    path('add/', views.config_add, name='config_add'),
]