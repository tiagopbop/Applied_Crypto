from ecdsa import SigningKey, NIST192p
import hashlib

print("--- (a) Key Generation ---")
sk = SigningKey.generate(curve=NIST192p) 

pk = sk.verifying_key

print(f"Private Key (hex): {sk.to_string().hex()}")
print(f"Public Key (hex):  {pk.to_string().hex()}")

print("\n--- (b) Signing ---")
message = b"Applied Cryptography Week 10"
print(f"Message: {message.decode()}")

signature = sk.sign(message, hashfunc=hashlib.sha256)

print(f"Signature (hex): {signature.hex()}")

print("\n--- (c) Verification ---")
try:
    is_valid = pk.verify(signature, message, hashfunc=hashlib.sha256)
    print(f"Signature Valid? {is_valid}")
except:
    print("Signature Valid? False")

print("\n[Testing with tampered message...]")
try:
    pk.verify(signature, b"Tampered Message", hashfunc=hashlib.sha256)
    print("Tampered Valid? True")
except:
    print("Tampered Valid? False (Expected)")

