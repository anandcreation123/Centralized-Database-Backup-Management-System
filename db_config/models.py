from django.db import models
from applications.models import Application
from .crypto_utils import encrypt_value, decrypt_value


class DatabaseConfig(models.Model):
    class BackupMethod(models.TextChoices):
        DUMP = 'DUMP', 'Native Dump (mysqldump/pg_dump)'
        SNAPSHOT = 'SNAPSHOT', 'Snapshot'

    application = models.OneToOneField(Application, on_delete=models.CASCADE, related_name='db_config')
    hostname = models.CharField(max_length=200)
    port = models.IntegerField(default=3306)
    db_username = models.CharField(max_length=150)
    encrypted_password = models.TextField(blank=True)
    backup_method = models.CharField(max_length=20, choices=BackupMethod.choices, default=BackupMethod.DUMP)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def set_password(self, raw_password):
        self.encrypted_password = encrypt_value(raw_password)

    def get_password(self):
        return decrypt_value(self.encrypted_password)

    def __str__(self):
        return f"DB Config for {self.application.app_name}"