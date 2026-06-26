from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    model = User
    fieldsets = UserAdmin.fieldsets + (
        ('Role Info', {'fields': ('role', 'department')}),
    )
    list_display = ['username', 'email', 'role', 'is_staff', 'is_active']


admin.site.register(User, CustomUserAdmin)