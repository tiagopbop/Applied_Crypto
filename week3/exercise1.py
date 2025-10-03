import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# Generate random 32-byte key (256-bit AES) and 16-byte IV
key = os.urandom(32)
iv = os.urandom(16)

# Create cipher object with AES algorithm and CBC mode
cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
encryptor = cipher.encryptor()

# Read the file as binary
with open("text1.txt", "rb") as text:
    content = text.read()

# Encrypt the content
ct = encryptor.update(content) + encryptor.finalize()

# Create decryptor and decrypt
decryptor = cipher.decryptor()
decrypted = decryptor.update(ct) + decryptor.finalize()