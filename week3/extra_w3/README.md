# Extras

## Q1: 


## Q2

### IND-CPA Attack Algorithm

**1. Encryption Query:**
- Send message `m` (e.g., `m = 0^128`)
- Receive `c = Enc(k, m)` using the fixed IV

**2. Challenge Messages:**
- `m₀ = m` (same as step 1)
- `m₁ = different message` (e.g., `1^128`)
- Receive `c* = Enc(k, mₐ)`

**3. Decide b:**
- if c* == c:
- return b' = 0
- else:
- return b' = 1

### Why It Works

With a fixed IV, CBC encryption is **deterministic**:
- Same plaintext → same ciphertext
- If `b = 0`: `c* = Enc(k, m₀) = c` (matches)
- If `b = 1`: `c* = Enc(k, m₁) ≠ c` (different)

**Success probability: 1** (completely breaks IND-CPA)

The fixed IV removes randomness, making identical plaintexts

## Q3: Attack on AES-CBC with Predictable IV

### Problem Setup
- IV is generated as: `IV = E(k, n)` (nonce encrypted with same key)
- Then encrypt message with AES-CBC using this IV
- IV is predictable if we can choose the nonce

### P1: IND-CPA Attack Algorithm

**1. First Encryption Query:**
- Choose nonce `n₁ = 0^l` (block of zeros)
- Choose message `m₁ = 0^l` (block of zeros)
- Send `(m₁, n₁)` to defender
- Receive `c₁ = Enc(k, m₁, n₁)`
- IV₁ = E(k, 0^l), and `c₁[0] = E(k, m₁ ⊕ IV₁) = E(k, 0 ⊕ E(k, 0)) = E(k, E(k, 0))`

**2. Second Encryption Query:**
- Choose `n₂ = c₁[0]` (use first ciphertext block as nonce!)
- Choose message `m₂ = 0^l`
- Send `(m₂, n₂)` to defender
- Receive `c₂ = Enc(k, m₂, n₂)`
- IV₂ = E(k, c₁[0]) = E(k, E(k, E(k, 0)))
- So `c₂[0] = E(k, 0 ⊕ IV₂) = E(k, E(k, E(k, E(k, 0))))`

**3. Challenge Messages:**
- `m₀ = 0^l`
- `m₁ = c₁[0]` (first ciphertext block from query 1)
- Submit `(m₀, m₁)` with nonce `n* = c₁[0]`
- Receive `c* = Enc(k, mₐ, n*)`

**4. Decide b:**
* IV* = E(k, c₁[0])  // predictable!
* if c*[0] == c₂[0]:
  
  return b' = 0  // encrypted m₀ = 0, same as query 2
* else:
   
   return b' = 1  // encrypted m₁ = c₁[0]

### Why It Works

**If b = 0:**
- `c*[0] = E(k, m₀ ⊕ IV*) = E(k, 0 ⊕ E(k, c₁[0])) = c₂[0]` ✓ Match!

**If b = 1:**
- `c*[0] = E(k, m₁ ⊕ IV*) = E(k, c₁[0] ⊕ E(k, c₁[0])) ≠ c₂[0]` Different!

The predictable IV allows us to craft messages that produce detectable patterns.

---

### P2: Python Program

```python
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

```
## **Output**

![Q3_1](images/q3_1.png)

## Q4





