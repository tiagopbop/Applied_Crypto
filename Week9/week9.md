# Week 9 


## Q1. Compute the following discrete logarithms:

### Q1.1. log2(13) in Z23, i.e., find x s.t. 2x ≡ 13 (mod 23)


- x = 0:  2^0  = 1   ≡ 1  (mod 23)
- x = 1:  2^1  = 2   ≡ 2  (mod 23)
- x = 2:  2^2  = 4   ≡ 4  (mod 23)
- x = 3:  2^3  = 8   ≡ 8  (mod 23)
- x = 4:  2^4  = 16  ≡ 16 (mod 23)
- x = 5:  2^5  = 32  ≡ 9  (mod 23)
- x = 6:  2^6  = 64  ≡ 18 (mod 23)
- x = 7:  2^7  = 128 ≡ 13 (mod 23)

**2^7 = 128 -> 128 = 5*23 + 13**

### Q1.2. log10(22) in Z47.

- x = 0:  10^0  = 1      ≡ 1  (mod 47)
- x = 1:  10^1  = 10     ≡ 10 (mod 47)
- x = 2:  10^2  = 100    ≡ 6  (mod 47)
- x = 3:  10^3  = 1000   ≡ 13 (mod 47)
- x = 4:  10^4  = 10000  ≡ 36 (mod 47)
- x = 5:  10^5  = 100000 ≡ 31 (mod 47)
- ...
- x = 11: 10^11 ≡ 22 (mod 47) 

### Q1.3. log627(608) in Z941.

**TBD**

--- 

## Q2. Alice and Bob agree to use the prime p = 1373 and the base g = 2 for a Diffie-Hellman key exchange. Alice sends Bob the value A = 974. Bob asks your assistance, so you tell him to use the secret exponent b = 871. What is the value B should Bob send to Alice, and what is the secret shared value? Can you guess the secret exponent used by Alice? Check the exponent used by Alice that you found to see if it matches the secret shared value computed by Bob.

**2.1** 
- B = g^b mod p
- B = 2^871 mod 1373 = `805`

**2.2** 
- K = A^b mod p
- K = 974^871 mod 1373 = `397`

**2.3** 
- g^a ≡ A (mod p)
- 2^a ≡ 974 (mod 1373)
- a = 587

- **2^587 mod 1373 = 974**


**2.4**
- K = B^a mod p
- K = 805^587 mod 1373
- **K = 397**


## Q3. In the Diffie-Hellman protocol, and given the public parameters p, prime, and g ∈ Zp, each participant selects a secret number x and sends the other participant gx mod p. What would happen if the participants send each other xg mod p instead? Give one method Alice and Bob could use to agree on a key. Can Eve (a passive attacker) break the system without finding the secret numbers? Can Eve finf the secret numbers?

- Alice sends: A = ag mod p
- Bob sends: B = bg mod p
- This is just **multiplication**, not exponentiation


Alice and Bob could try to agree on a key using:

**Method 1: Multiply the received values**
```
Alice computes: K_A = a(bg mod p) = abg mod p
Bob computes:   K_B = b(ag mod p) = abg mod p
```

They get the same key: **K = abg mod p**

**Method 2: Add and multiply**
```
K = a·B + b·A mod p
K = a(bg) + b(ag) = 2abg mod p
```

`It's insecure`

- Step 1: Eve computes A × B mod p
        A × B = (ag)(bg) mod p
              = ab·g^2 mod p

- Step 2: Eve computes g^2 mod p (she knows g and p)

- Step 3: Eve computes g^(-2) mod p (modular inverse of g^2)

- Step 4: Eve computes K:
        K = (A × B) × g^(-2) mod p
          = (ab·g^2) × g^(-2) mod p
          = ab·g mod p

2. **Method to agree on key:**
   - Alice computes: K = a × B mod p = a(bg) mod p = abg mod p
   - Bob computes: K = b × A mod p = b(ag) mod p = abg mod p

3. **Can Eve break the system without finding secret numbers?**
   - **YES!** Eve can compute K = (A × B) × g^(-2) mod p

4. **Can Eve find the secret numbers?**
   - **YES!** Eve can easily find both a and b using:
     - a = A × g^(-1) mod p
     - b = B × g^(-1) mod p
