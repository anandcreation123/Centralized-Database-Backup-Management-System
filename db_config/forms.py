from django import forms
from .models import DatabaseConfig

class DatabaseConfigForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(),
        required=False
    )

    class Meta:
        model = DatabaseConfig
        fields = [
            'application',
            'hostname',
            'port',
            'db_username',
            'password',
            'backup_method'
        ]