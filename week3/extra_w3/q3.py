from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import os

def encrypt_with_nonce(key, message, nonce):
    # Generate IV by encrypting the nonce
    cipher_iv = AES.new(key, AES.MODE_ECB)
    iv = cipher_iv.encrypt(nonce)
    
    # Encrypt message with CBC using generated IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(message)
    
    return ciphertext

def attack():
    # Setup
    key = get_random_bytes(16)
    block_size = 16
    
    print("=== IND-CPA Attack on Predictable IV ===\n")
    
    # Query 1: Encrypt 0^l with nonce 0^l
    m1 = b'\x00' * block_size
    n1 = b'\x00' * block_size
    c1 = encrypt_with_nonce(key, m1, n1)
    
    print(f"Query 1:")
    print(f"  Message m1: {m1.hex()}")
    print(f"  Nonce n1:   {n1.hex()}")
    print(f"  Cipher c1:  {c1.hex()}")
    print(f"  c1[0]:      {c1[:block_size].hex()}\n")
    
    # Query 2: Use c1[0] as nonce
    m2 = b'\x00' * block_size
    n2 = c1[:block_size]  # Use first block of c1 as nonce
    c2 = encrypt_with_nonce(key, m2, n2)
    
    print(f"Query 2:")
    print(f"  Message m2: {m2.hex()}")
    print(f"  Nonce n2:   {n2.hex()} (= c1[0])")
    print(f"  Cipher c2:  {c2.hex()}")
    print(f"  c2[0]:      {c2[:block_size].hex()}\n")
    
    # Challenge: Choose m0 and m1
    m0 = b'\x00' * block_size
    m1 = c1[:block_size]  # Use c1[0]
    n_challenge = c1[:block_size]
    
    print(f"Challenge:")
    print(f"  m0:         {m0.hex()}")
    print(f"  m1:         {m1.hex()} (= c1[0])")
    print(f"  Nonce:      {n_challenge.hex()}\n")
    
    # Simulate both cases
    print("=== Testing both cases ===\n")
    
    # Case b = 0
    c_star_0 = encrypt_with_nonce(key, m0, n_challenge)
    print(f"If b=0 (encrypt m0):")
    print(f"  c*[0]:      {c_star_0[:block_size].hex()}")
    print(f"  c2[0]:      {c2[:block_size].hex()}")
    print(f"  Match?      {c_star_0[:block_size] == c2[:block_size]}")
    print()
    
    # Case b = 1
    c_star_1 = encrypt_with_nonce(key, m1, n_challenge)
    print(f"If b=1 (encrypt m1):")
    print(f"  c*[0]:      {c_star_1[:block_size].hex()}")
    print(f"  c2[0]:      {c2[:block_size].hex()}")
    print(f"  Match?      {c_star_1[:block_size] == c2[:block_size]}")
    print()
    
    print("=== Attack Success ===")
    print("We can distinguish b=0 from b=1 with probability 1!")
    print("IND-CPA security is broken.")

if __name__ == "__main__":
    attack()