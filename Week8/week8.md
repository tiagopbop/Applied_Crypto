# Week 8

## Exercise 1 - In a public-key system using RSA, you intercept the ciphertext C = 20 sent to a user whose public key is e = 13, n = 77. What is the plaintext M 

n = 77 <=> p*q = 77 <=> p = 7 && q = 11

0(n) = (p-1)(q-1) = 60

13 * d = 1 mod 60

- 60:13 = 3*13 + 8
- 13:8 = 1*8 + 5
- 8:5 = 1*5 + 3
- 5:3 = 1*3+2
- 3:2 = 1*2 + 1
- 2:1 = 2 + 0

**13 and 60 are coprime (no other common diviser besides 1). This condition is necessary for `e` to have a modular reverse.**

Now we need to backtrack to express the GCD as a linear combination:

Objective -> `1 = x*13 + y*60`

To start we use the last non-zero remainder:

- 1 = 3 - 1*2
- 1 = 3 - 1*(5 - 1*3)
- 1 = 3 - 5 + 3
- 1 = 2*3 - 5
- 1 = 2*(8 - 1*5) - 5
- 1 = 2*8 - 3*5  
- 1 = 2*8 - 3*(13 - 1*8)
- 1 = 2*8 - 3*13 + 3*8
- 1 = 5*8 - 3*13
- 1 = 5*(60 - 4*13) - 3*13
- 1 = 5*60 - 20*13 - 3*13
- 1 = 5*60 - 23*13

**`x=-23` && `y=5`**

**Result: `-23` is the modelar inverse of `13mod60`:**

**d = -23 + 60 = 37**

Now we can just decrypt the message:

- M = c^d mod n
- M = 20^37 mod 77 = 48

### R: M = 48

---

## Exercise 2 - In a RSA system, the public key of a given user is e = 65, n = 2881. What is the private key of this user?

n = p * q

2881 = 43 * 67

0(n) = (p-1)*(q-1) = 42 * 66 = 2772

e*d = 1 mod 2772

65*d = 1 mod 2772

- 2772:65 = 65*42 + 42
- 65:42 = 42*1 + 23
- 42:23 = 23*1 + 19
- 23:19 = 19*1 + 4
- 19:4 = 4*4 + 3
- 4:3 = 3*1 + 1
- 3:1 = 3*1 + 0

**65 and 2772 are coprime (no other common diviser besides 1). This condition is necessary for `e` to have a modular reverse.**

- 1 = 4 - 1*3 
- 1 = 3 - 1*(19 - 4*4) <=> 1 = 5*4 - 19*1
- 1 = 5*(23-19) - 19*1 <=> 1 = 5*23 - 6*19 
- 1 = 5*23 - 6*(42 - 23) <=> 1 = 11*23 - 6*42
- 1 = 11*(65 - 42) - 6*42 <=> 1 = 11*65 - 17*42
- 1 = 11*65 -17*(2772 - 42*65) = 11*65 - 17*2772 + 714*65 <=> 1 = 725*65 - 17*2772

**75*65 = 1 mod 2772, so the modular inverse equals 725**

### R: The private key, d, is equal to `725`.


## Exercise 3 - Suppose Bob uses the RSA cryptosystem with a very large modulus n for which the factorisation cannot be found in a reasonable amount of time. Suppose Alice sends an enciphered message to Bob containing only her phone number: numbere (mod n). Is this safe?

Sending a phone number with plain RSA is unsafe because the message space is small and predictable. An attacker can easily encrypt all possible numbers with the public key and match the ciphertext, so proper padding (e.g., RSA-OAEP) is required for security.

## Exercise 4 - Programming assignment: Write a python program that implements this strategy and test it for large primes.

```Python
import random, math

def isprime(n):
    if n < 2: return False
    for i in range(2, int(math.sqrt(n))+1):
        if n % i == 0: return False
    return True

def gen_prime(bits=16):
    while True:
        x = random.getrandbits(bits)
        if isprime(x): return x

def mod_inverse(a, m):
    m0, x0, x1 = m, 0, 1
    while a > 1:
        q = a // m
        a, m = m, a % m
        x0, x1 = x1 - q*x0, x0
    return x1+m0 if x1 < 0 else x1

def gen_keys(bits=16):
    p, q = gen_prime(bits), gen_prime(bits)
    n, phi = p*q, (p-1)*(q-1)
    e = 65537 if math.gcd(65537, phi)==1 else 3
    d = mod_inverse(e, phi)
    return (e,n), (d,n)

def encrypt(m, pub): e,n=pub; return pow(m,e,n)

def decrypt(c, priv): d,n=priv; return pow(c,d,n)

if __name__=="__main__":
    pub, priv = gen_keys(16)
    msg = 12345
    c = encrypt(msg, pub)
    print("cipher:", c)
    print("decrypted:", decrypt(c, priv))

```

## Exercise 5 - In the RSA public-key encryption scheme, each user has a public key e and a private key d. Suppose Bob leaks his private key. Rather than generating a new modus, he decides to generate a new public key e and a new private key d. Is this safe?

No, it is not safe. Once Bob’s private key is leaked, the factorization of nn (the primes p and q) can be derived from it. With pp and qq known, anyone can compute 0(n) and generate valid pairs of (e,d)(e, d). Therefore, simply changing ee and dd without creating a new modulus n does not restore security. Bob must generate a completely new modulus with fresh primes.