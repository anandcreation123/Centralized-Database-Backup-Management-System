from django.db import models


class Application(models.Model):
    class DatabaseType(models.TextChoices):
        MYSQL = 'MYSQL', 'MySQL'
        POSTGRESQL = 'POSTGRESQL', 'PostgreSQL'
        SQLSERVER = 'SQLSERVER', 'SQL Server'
        MONGODB = 'MONGODB', 'MongoDB'

    class Environment(models.TextChoices):
        DEVELOPMENT = 'DEVELOPMENT', 'Development'
        UAT = 'UAT', 'UAT'
        PRODUCTION = 'PRODUCTION', 'Production'

    app_name = models.CharField(max_length=150)
    database_type = models.CharField(max_length=20, choices=DatabaseType.choices)
    server_name = models.CharField(max_length=150, help_text="Server Name or IP")
    database_name = models.CharField(max_length=150)
    environment = models.CharField(max_length=20, choices=Environment.choices)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.app_name} ({self.database_type})"