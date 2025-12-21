# Extras Week 10

## Q1 - Man-in-The-Middle

Using the script at [mitm.py](mitm.py) we were able to achieve this results: 

![mitm](images/mitm.png)


**Why This Attack Works:**

- **Configuration File Manipulation:** The attack modifies `config_alice` and `config_bob` to redirect their connections. Since these files have no integrity protection, Alice and Bob unknowingly connect to the MITM instead of each other.

- **Lack of Authentication:** The Diffie-Hellman protocol itself doesn't authenticate the parties. Alice can't verify that the g^y she receives actually came from Bob, and Bob can't verify that g^x came from Alice.

- **Two Separate Key Exchanges:** The MITM performs two independent Diffie-Hellman exchanges:
    - With Alice: MITM uses secret m1, establishing shared secret K_Alice = g^(x·m1)
    - With Bob: MITM uses secret m2, establishing shared secret K_Bob = g^(y·m2)


- **Complete Knowledge:** The MITM knows both secrets because:
    - K_Alice = (g^x)^m1 (MITM received g^x and knows m1)
    - K_Bob = (g^y)^m2 (MITM received g^y and knows m2)


## Q2 - ECC

## Q2.1. - Proof that the scheme works

**Given:**
- Private key: `skA`
- Public key: `pkA = skA · G`
- Signature: `σ = m - k · skA · G`
- Sent: `(m, k, σ)`

**Verification:** Check if `m = σ + k · pkA`

**Proof:**
```
σ + k · pkA = (m - k · skA · G) + k · pkA
            = m - k · skA · G + k · (skA · G)
            = m - k · skA · G + k · skA · G
            = m
```

`The verification works correctly.`

### Q2.2. - Forgery attack

**Attack:** Anyone can forge a signature on any message `m'` without knowing `skA`.

**Steps:**
1. Pick any random `k'`
2. Compute `σ' = m' - k' · pkA` (pkA is public!)
3. Send `(m', k', σ')`

**Why it works:**
```
σ' + k' · pkA = (m' - k' · pkA) + k' · pkA
              = m'
```

`The verification succeeds.`

**Vulnerability:** Since `k` is revealed and `pkA` is public, anyone can compute valid signatures. The secret key `skA` is not needed because `k · skA · G = k · pkA`.


## Q3 - ElGamal

- **Key Generation:** Private key `x`, Public key `X = g^x`
- **Encryption of `m`:** Pick random `s`, compute `Y = g^s`, `c = m · X^s`, return `(Y, c)`
- **Decryption of `(Y, c)`:** Compute `m = c · Y^(-x)`

## Q3.1. - Why decryption works

**Goal:** Show that `c · Y^(-x) = m`

**Proof:**
```
c · Y^(-x) = (m · X^s) · (g^s)^(-x)
           = (m · (g^x)^s) · (g^s)^(-x)
           = m · g^(x·s) · g^(-s·x)
           = m · g^(x·s - s·x)
           = m · g^0
           = m · 1
           = m
```

`Decryption correctly recovers the message.`

## Q3.2. - Discrete logarithm and confidentiality

**Confidentiality relies on:**

Given ciphertext `(Y, c) = (g^s, m · X^s)`, an attacker needs to recover `m`.

To decrypt without knowing `x`:
- The attacker knows `Y = g^s` and needs `X^s = (g^x)^s`
- This requires computing `X^s` from `X` and `Y`
- Equivalently, they need to find `s` from `g^s` (the discrete log problem)

**Why it's hard:**
- Computing `s` from `Y = g^s` is the discrete logarithm problem (hard)
- Without `s`, cannot compute `X^s` to cancel it from `c = m · X^s`
- Without `x`, cannot compute `Y^x = g^(s·x) = X^s` to cancel it

`The scheme's security depends on the hardness of the discrete logarithm problem.`

## Q3.3. - Malleability attack

**Attack:** Given ciphertext `c = (Y, c) = (g^s, m · X^s)` that encrypts message `m`, create `c'` that encrypts a related message.

**Method:**

Pick a multiplier `k` and create:
```
c' = (Y, c · k) = (g^s, k · m · X^s)
```

**Verification:**
```
Dec(c') = (c · k) · Y^(-x)
        = (k · m · X^s) · (g^s)^(-x)
        = k · m · X^s · X^(-s)
        = k · m
```

The modified ciphertext `c'` decrypts to `k · m`.

**Why this works:**
- ElGamal encryption is multiplicatively homomorphic
- Since `c = m · X^s`, we can multiply it by any value `k`
- The decryption process will multiply the plaintext by `k`
- The attacker doesn't need to know `m`, `s`, or `x`

**Example:**
- Attacker gets encryption of `m = 100`
- Creates `c' = (Y, c · 2)`
- `c'` decrypts to `200`