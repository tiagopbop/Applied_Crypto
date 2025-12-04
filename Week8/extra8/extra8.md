# Extra week 8

## Q1. Implementing Authenticated Encryption

The first exercise can be found in the following files.

- [Alice](alice.py) 
- [Bob](bob.py)
- [Gen](gen.py)

## Q2. Signing with RSA

### Q2.1. Show how this signature can never be shown to be unforgeable, by constructing a valid signature for a message without knowledge of the private key d.

Want to forge signature for M = 15:

Choose M₁ = 3 and M₂ = 5 (since 3 × 5 = 15)
Get legitimate signatures: 01 = 3^d mod N and 02 = 5^d mod N
Compute forged signature: 0 = (01 × 02) mod N

The verifier will accept this as a valid signature for M = 15, even though we never had M = 15 signed!

**Conclusion:**
This scheme cannot be unforgeable because the signature operation preserves multiplication. Anyone can combine existing signatures to create new valid signatures without knowing the private key

### Q2.2. What properties of the hash functions are we using to ensure that the previous attack no longer works?

We are using 3 properties:

- Pre-image Resistance
- Collision Resistance
- Second Pre-image Resistance 

**RSA vs FDH**

In RSA:
- Know: M1 × M2 = M
- Get: 01 = M1^d, 02 = M2^d
- Forge: 0 = 01 × 02 = M^d (works!)

IN FDH:
- Get: 01 = H(M1)^d, 02 = H(M2)^d
- Compute: 03 = 01 × 02 = (H(M1) × H(M2))^d
- Problem: Need M3 where H(M3) = H(M1) × H(M2)
- Result: Can't find M3 due to pre-image resistance 