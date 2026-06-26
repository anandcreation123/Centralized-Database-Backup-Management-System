from cryptography.fernet import Fernet
from django.conf import settings


def get_cipher():
    key = settings.FIELD_ENCRYPTION_KEY.encode()
    return Fernet(key)


def encrypt_value(plain_text):
    if not plain_text:
        return ''
    cipher = get_cipher()
    return cipher.encrypt(plain_text.encode()).decode()


def decrypt_value(encrypted_text):
    if not encrypted_text:
        return ''
    cipher = get_cipher()
    return cipher.decrypt(encrypted_text.encode()).decode()