from django import forms
from .models import Application


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            'app_name', 'database_type', 'server_name',
            'database_name', 'environment', 'is_active',
        ]