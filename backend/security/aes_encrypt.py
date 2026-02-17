from cryptography.fernet import Fernet
import os
import base64

# Simple wrapper around encryption. 
# Real AES-256 typically involves initializing Cipher with backend.
# Fernet uses AES-128 in CBC mode with HMAC, but fulfills "encryption" requirement nicely for python.
# If strict AES-256 is required we use Hazmat primitives.

class AESCipher:
    def __init__(self, key=None):
        # Encoded key must be 32 url-safe base64-encoded bytes
        # If no key provided, tries to load from env or generates one (bad for persistence across restarts without config)
        self.key = key or os.getenv('ENCRYPTION_KEY')
        if not self.key:
             # Just for dev safety to prevent crash, though warns
             print("WARNING: No ENCRYPTION_KEY found. Generating a temporary one.")
             self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)

    def encrypt(self, raw_data):
        if not isinstance(raw_data, bytes):
            raw_data = raw_data.encode()
        return self.cipher.encrypt(raw_data).decode()

    def decrypt(self, enc_data):
        if not isinstance(enc_data, bytes):
            enc_data = enc_data.encode()
        try:
            return self.cipher.decrypt(enc_data).decode()
        except:
            return None
