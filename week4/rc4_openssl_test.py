#!/usr/bin/env python3

class RC4:
    def __init__(self, key):
        self.key = key
        self.S = list(range(256))
        self.key_schedule()
    
    def key_schedule(self):
        j = 0
        for i in range(256):
            j = (j + self.S[i] + self.key[i % len(self.key)]) % 256
            self.S[i], self.S[j] = self.S[j], self.S[i]
    
    def crypt(self, data):
        i = j = 0
        output = []
        for byte in data:
            i = (i + 1) % 256
            j = (j + self.S[i]) % 256
            self.S[i], self.S[j] = self.S[j], self.S[i]
            K = self.S[(self.S[i] + self.S[j]) % 256]
            output.append(byte ^ K)
        return bytes(output)


# Step 1: Create a test file
print("Step 1: Creating test file...")
with open('test.txt', 'w') as f:
    f.write('Hello, this is a test!')

# Step 2: Encrypt with Python
print("Step 2: Encrypting with Python...")
key = b'mykey'
rc4 = RC4(key)
with open('test.txt', 'rb') as f:
    plaintext = f.read()
encrypted = rc4.crypt(plaintext)
with open('python.enc', 'wb') as f:
    f.write(encrypted)
print(f"  Encrypted: {encrypted.hex()}")

# Step 3: Decrypt with OpenSSL
print("\nStep 3: Decrypt Python file with OpenSSL")
print("  Run this command:")
print(f"  openssl enc -rc4 -d -K {key.hex()} -in python.enc -out openssl_decrypted.txt -nopad")
print("  Then check: cat openssl_decrypted.txt")

# Step 4: Encrypt with OpenSSL
print("\nStep 4: Encrypt with OpenSSL")
print("  Run this command:")
print(f"  openssl enc -rc4 -K {key.hex()} -in test.txt -out openssl.enc -nopad")

# Step 5: Decrypt OpenSSL file with Python
print("\nStep 5: After running Step 4, decrypt OpenSSL file with Python")
print("  Run this Python code:")
print("""
  rc4 = RC4(b'mykey')
  with open('openssl.enc', 'rb') as f:
      encrypted = f.read()
  decrypted = rc4.crypt(encrypted)
  print(decrypted.decode('utf-8'))
""")

print("\n" + "="*50)
print("If both decrypt correctly, RC4 is compatible!")
print("="*50)