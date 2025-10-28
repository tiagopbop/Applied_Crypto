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

This hash-collision finding solution, solves the problem of attacks such 
as *Naive Birthday Attacks*, where the attacks require too much memory. 

__How does the Rho method work?__

Assuming we have two pointers, a fast and a slow pointer, that both point to
the same initial value. If we make the fast pointer hash the pointed value 
twice in a row, while the slow pointer only hash it once, eventually they 
will both enter a cycle.

__Why are there cycles?__

Loops r a result of the hash's collisions. Since an hash can take an 
arbitrarily long input and always outputs a fixed size digest, there will 
necessarily be preimages that hash to the same image. This is the pigeonhole 
principle. 
So, a hash that's n bits long, will have 2^n different digests. 

This means that if we keep hashing a value, inevitably our digests will
repeat (cycle), since there r at most 2^n digests. 

__What's the point of using two pointers?__

We know that, eventually, with enough hash operations, our pointer will reach
a cycle, however, how do we know we are in the cycle? By using a fast and slow 
pointer, we ensure that the pointers will only point to the same value ONCE 
they're inside the cycle. 
If there were no cycles, because the fast pointer is
moving twice as fast, there would no way for them to meet each other. 

__How long would it take to find collisions?__ 

Since we're working with L = 5, then that means we're using 40-bit hashes. 
This means that we have a total of 2^40 digests. 

Given the birthday paradox, we know that if we just want to find any collision 
in a keyspace, then it will take 2^40/2 = 2^20 operations. 
However, since we're doing 2 hash evaluations for the fast pointer and one 
for the slow pointer it would take more than just 2^20 operations, more like 
2^20 * 3 to find a collision (or at least to find that we're in the 
cycle).

__How does this scale with L?__ 

Given a larger L, the amount of possible hashes will increase, and the 
probability of a collision happening will decrease. 

For L = 10, or an 80-bit hash, the probability of a collision happening is 
1/(2^40) = 1/(2^80/2). 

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

