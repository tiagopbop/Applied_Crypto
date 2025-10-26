# Week 5 EXTRA

## Q1: Collision resistant Hash Functions

#### Question: Which of the proposed hash constructions H′ are also collision resistant? For those who are not, explain how one can construct an attacker against said hash function: i.e. how one can find two values m0, m1 such that H(m0) = h(m1)

**Collision resistant (CR):** 2, 4, 6

**NOT collision resistant:**

### 1. H′ = H(m) || H(m) || H(m)
- **Attack:** Any collision in H gives collision in H′
- If H(m₀) = H(m₁), then H′(m₀) = H′(m₁)

### 3. H′ = H(64)
- **Attack:** All inputs produce same output
- H′(m₀) = H′(m₁) for any m₀, m₁

### 5. H′ = H(m)[0...10]
- **Attack:** Truncation reduces output space from 2⁶⁴ to 2¹⁰
- Birthday attack finds collision in ~2⁵ attempts
- Only 1024 possible outputs → easy collisions

### 7. H′ = H(m) || H(m ⊕ 1|m|)
- **Attack:** Find m₀, m₁ where H(m₀) = H(m₁ ⊕ 1|m₁|)
- Then set m₁' = m₀ ⊕ 1|m₀|
- Results in H′(m₀) = H′(m₁')

### 8. H′ = H(m) if m = 0⁶⁴ ∨ m = 1⁶⁴, else H(m ⊕ 1|m|)
- **Attack:** Collision between special cases
- m₀ = 0⁶⁴ gives H′(m₀) = H(0⁶⁴)
- m₁ = 1⁶⁴ ⊕ 1⁶⁴ = 0⁶⁴, gives H′(1⁶⁴) = H(0⁶⁴)
- Therefore H′(0⁶⁴) = H′(1⁶⁴)

## Q2: Rho method to find Hash collisions

#### 1. Given a hash function with n-bit values, pick some random hash value h1 and define h′1 = h1.

#### 2. Compute h2 = H(h1) and h′2 = H(H(h′1)). In the first case, we apply the hash function once. In the second, we apply it twice.

#### 3. Iterate the process and compute hi+1 = H(hi) and h′i+1 = H(H(h′i)), until you reach a i such that h′i+1 = hi+1

#### 4. If this is the case, then you have found a loop within the possible hash values. How can we find the collision now? Complete the code in rho_exercise.py to do this. Also include a succinct analysis of how long it takes to find these collisions, both in cycle iterations and real time. How does this scale with L?

## Q3: Weak ciphers

### The code in ciphersuite_fsr.py contains a very poorly implemented “stream cipher’ ’.

#### 1. Consider the IND-CPA security experiment. How many calls to the encryption oracle do you have to do to succeed?

A: Just 1 encryption oracle call is sufficient to break IND-CPA security.   

#### 2. Describe how one can construct an attacker against the IND-CPA experiment running this encryption scheme.

1. Make one encryption query before the challenge:
 - Choose a known message M (e.g., 32 bytes of zeros)
 - Query the encryption oracle to get ciphertext C
 - Recover the keystream: K = M ⊕ C

2. Brute force the LFSR state (only 1,009 possibilities).

3. Predict the next keystream:
- Continue the LFSR from the recovered state
- Generate the keystream that will be used for the challenge ciphertext

4. Decrypt the challenge:
- Receive challenge ciphertext C* (encryption of either m0 or m1)
- XOR C* with the predicted keystream to recover the plaintext
- Compare with m0 and m1 to determine which was encrypted

**Once the attacker recovers the state, the deterministic nature of the LFSR means that he can predict all future keystream bytes.**

