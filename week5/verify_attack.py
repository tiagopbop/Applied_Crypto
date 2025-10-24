from cryptography.hazmat.primitives import hashes

with open('secret_key.bin', 'rb') as f:
    k = f.read()

with open('extended_message.bin', 'rb') as f:
    m_prime = f.read()

with open('extended_hash.bin', 'rb') as f:
    attack_hash = f.read()

digest = hashes.Hash(hashes.SHA256())
digest.update(k + m_prime)
h_prime = digest.finalize()

print(f"Computed: {h_prime.hex()}")
print(f"Attack:   {attack_hash.hex()}")
print(f"Match: {h_prime == attack_hash}")