from cryptography.fernet import Fernet
import os

SECRET_KEY = os.getenv("ENCRYPTION_KEY")

cipher = Fernet(SECRET_KEY)

def encrypt_value(value):
    return cipher.encrypt(value.encode()).decode()

def decrypt_value(value):
    return cipher.decrypt(value.encode()).decode()