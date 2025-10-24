import struct
import HashTools

with open('message.bin', 'rb') as f:
    m = f.read()

with open('hash.bin', 'rb') as f:
    h = f.read()

key_length = 16
additional_data = b" and 50 coins to Eve"

magic = HashTools.new("sha256")
m_prime, h_prime_hex = magic.extension(
    secret_length=key_length,
    original_data=m,
    append_data=additional_data,
    signature=h.hex()
)

h_prime = bytes.fromhex(h_prime_hex)

with open('extended_message.bin', 'wb') as f:
    f.write(m_prime)

with open('extended_hash.bin', 'wb') as f:
    f.write(h_prime)

print(f"Original: {m}")
print(f"Extended: {m_prime}")
print(f"Hash: {h_prime.hex()}")