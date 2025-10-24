from cryptography.hazmat.primitives import hashes
import os

k = os.urandom(16)
m = b"Alice sends 100 coins to Bob"

digest = hashes.Hash(hashes.SHA256())
digest.update(k + m)
h = digest.finalize()

with open('secret_key.bin', 'wb') as f:
    f.write(k)

with open('message.bin', 'wb') as f:
    f.write(m)

with open('hash.bin', 'wb') as f:
    f.write(h)

print(f"Key: {k.hex()}")
print(f"Message: {m}")
print(f"Hash: {h.hex()}")