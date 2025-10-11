#!/usr/bin/env python3

class RC4:
    def __init__(self, key):
        """Initialize RC4 with a key"""
        self.key = key
        self.S = list(range(256))  # State array
        self.key_schedule()
    
    def key_schedule(self):
        """KSA - Key Scheduling Algorithm"""
        j = 0
        key_length = len(self.key)
        
        # Mix the key into the state array
        for i in range(256):
            j = (j + self.S[i] + self.key[i % key_length]) % 256
            self.S[i], self.S[j] = self.S[j], self.S[i]  # Swap
    
    def prga(self, data):
        """PRGA - Pseudo-Random Generation Algorithm"""
        i = 0
        j = 0
        output = []
        
        # Generate keystream and XOR with data
        for byte in data:
            i = (i + 1) % 256
            j = (j + self.S[i]) % 256
            self.S[i], self.S[j] = self.S[j], self.S[i]  # Swap
            
            K = self.S[(self.S[i] + self.S[j]) % 256]  # Keystream byte
            output.append(byte ^ K)  # XOR with input byte
        
        return bytes(output)
    
    def encrypt(self, plaintext):
        """Encrypt plaintext (same as decrypt due to XOR)"""
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        return self.prga(plaintext)
    
    def decrypt(self, ciphertext):
        """Decrypt ciphertext (same as encrypt due to XOR)"""
        return self.prga(ciphertext)


def encrypt_file(input_file, output_file, key):
    """Encrypt a file using RC4"""
    # Convert key to bytes if it's a string
    if isinstance(key, str):
        key = key.encode('utf-8')
    
    # Read the file
    with open(input_file, 'rb') as f:
        data = f.read()
    
    # Encrypt
    rc4 = RC4(key)
    encrypted = rc4.encrypt(data)
    
    # Write encrypted data
    with open(output_file, 'wb') as f:
        f.write(encrypted)
    
    print(f"File encrypted: {input_file} -> {output_file}")


def decrypt_file(input_file, output_file, key):
    """Decrypt a file using RC4"""
    # Convert key to bytes if it's a string
    if isinstance(key, str):
        key = key.encode('utf-8')
    
    # Read the encrypted file
    with open(input_file, 'rb') as f:
        data = f.read()
    
    # Decrypt (same as encrypt in RC4)
    rc4 = RC4(key)
    decrypted = rc4.decrypt(data)
    
    # Write decrypted data
    with open(output_file, 'wb') as f:
        f.write(decrypted)
    
    print(f"File decrypted: {input_file} -> {output_file}")


# Example usage
if __name__ == "__main__":
    # Example 1: Encrypt/decrypt a string
    key = "mysecretkey"
    rc4 = RC4(key.encode('utf-8'))
    
    plaintext = "Hello, this is a secret message!"
    print(f"Original: {plaintext}")
    
    encrypted = rc4.encrypt(plaintext)
    print(f"Encrypted (hex): {encrypted.hex()}")
    
    # Need new RC4 instance for decryption (resets state)
    rc4 = RC4(key.encode('utf-8'))
    decrypted = rc4.decrypt(encrypted)
    print(f"Decrypted: {decrypted.decode('utf-8')}")
    
    print("\n" + "="*50 + "\n")
    
    # Example 2: Encrypt/decrypt a file
    # Create a test file
    with open('test.txt', 'w') as f:
        f.write('This is a test file for RC4 encryption.')
    
    # Encrypt the file
    encrypt_file('test.txt', 'test.txt.enc', 'mypassword')
    
    # Decrypt the file
    decrypt_file('test.txt.enc', 'test_decrypted.txt', 'mypassword')
    
    # Verify
    with open('test_decrypted.txt', 'r') as f:
        print(f"Decrypted file content: {f.read()}")