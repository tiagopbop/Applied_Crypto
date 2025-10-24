# Extras

## Q1

### P1
If we know that the encrypted message was "Attack at Dawn!!" then we can do the 
following: 
1. Create a variable in a loop which takes the value 1 to 3 (inclusive). This 
is the `offset` variable. We do this because we know the last 1-3 bytes of the
key are the only ones which will take non-zero values, so we need to generate
the possible bytes for each of those lengths and append them to the beginning
of the key.
2. Generate a set of zero-bytes which will be the beginning of our key `key_beg`. 
From reading `ciphersuite_aesnotrand.py` we know that: The key is 16 bytes long
making it a 128-bit key. We know that its 13 first bytes will always 
be zero and the rest depend on the random generation which can either be 1, 2
or 3 bytes long.
3. Generate the last bytes based on the `offset` variable and append them to 
`key_beg`
4. Encrypt "Attack at Dawn!!" and check whether the encryption matches the one
done previously. If it does then we have found our key.

### P2
We know that only the last three bytes can take non-zero values, so we first 
calculate our keyspace (2^#bits):

1. If our offset (number of final bytes randomly generated) is
1 then our keyspace will be 2^8. 
2. If our offset is 2 then our keyspace will be 2^16
3. If our offset is 3 then our keyspace will be 2^24 

So the total keyspace is 2^24 + 2^16 + 2^8.

I then ran the script with a random message, so that I could time how long it
took to generate a key for every option in the keyspace:

`/usr/bin/time python3 q1.py `

The result was 2:16:73 (2min 16secs).

If we now increased the offset to 4 for example, our keyspace would be the
total keyspace for max offset 3 plus the keyspace for when offset is 4: 

2^32 + 2^24 + 2^16 + 2^8

This means that our keyspace will that of the total keyspace until the previous
offset (2^24 + 2^16 + 2^8) plus the keyspace of the previous offset times 
256 (2^24 * 256 = 2^32). Knowing that we can deduce that the time spent finding
the key (running the script) will increase by 256 times of the previous offset:

To calculate how long it takes to reach 3 hours we assume that the timespan 
to doubled is that of the previous calculation. We do this because 2^24 is 
0.996 of the total value, and that observation proves to be true for every
subsequent offset. 

So 2min 16secs is 136secs (offset 3)

3 = 136 seconds 

4 = 34952 seconds or 9hours 42mins (136 * 256 + 136)

So, for my machine, a single more random digit in the key  would take at
least 9 hours for it to decode. 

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

## Q4: Padding Attacks

### P1
If a message is already of size multiple of b then we have to add a padding of
the size of the block. 

We do this in order to avoid ambiguity. In order for decryption to work, we 
first decrypt the message and then remove the padding. The amount of padding
(bytes) to be removed is the value of the last byte. 
This works because in PKCS#7 the padding added are just multiple bytes where 
their value is the number of bytes added.

The problem with not inserting padding is that during the decryption process
we can't tell what's supposed to be the padding to be removed and what's 
supposed to be in the actual message: 

E.g.

Message to be sent: message0x01

Without Padding:    message0x01 

If we don't use padding the last byte of the message will be 0x01 
and but we won't know whether to remove the 0x01 or to leave it on. 

With Padding:       message0x010x0100x010x10...0x10       

This way, we will know that the actual message we are trying to send is 
`message0x01` since we clearly have a different padding at the end.

### P2 
If our decryption process produces an error whenever a padding error occurs, 
we can use a Padding Oracle Attack to byte-by-byte decrypt the message.

The CBC mode decrypts messages by taking the encryption of the previous block
and one-time-padding it with the decryption of the current block.

b2 is the main block and b1 is the previous block: 
P2 = C1 XOR D(k, C2)

Supposing we have access to the ciphertext, we can discover the plaintext of a
block by altering the previous block. This is done by: 

- We alter a byte in the previous ciphertext block (C1) 
- We feed it to the server along with the rest of the message. 
- If the server tells us that the padding is wrong, we can deduce that the 
last byte of the new plaintext is not correct (P2'). 
- If the server doesn't comment on the padding, we assume the padding is
correct, and in the case of the last byte, 0x01.
- Since we know this, and we know the formula for getting P2 we can get the
last byte of D(k, C2): lb(D(k, C2)) = lb(C1') XOR lb(P2') = lb(C1') XOR 0x01.
- We just need to do this for all bytes (each  time with increasing hexa numbers)
and we'll get the full D(k, C2) which
we can then XOR with C1 to get P2. 

We just start from the second-last block and move backwards from there. 






