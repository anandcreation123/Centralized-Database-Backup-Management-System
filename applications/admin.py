from django.contrib import admin
from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['app_name', 'database_type', 'environment', 'is_active', 'created_at']
    list_filter = ['database_type', 'environment', 'is_active']
    search_fields = ['app_name', 'server_name', 'database_name']