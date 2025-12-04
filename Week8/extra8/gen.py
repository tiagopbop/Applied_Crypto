import os

e_key = os.urandom(16) 
mac = os.urandom(32)  

# Write both keys to pw file
with open('pw', 'wb') as f:
    f.write(e_key)
    f.write(mac)

print("Keys generated and saved to 'pw' file")
print(f"Encryption key length: {len(e_key)} bytes")
print(f"MAC key length: {len(mac)} bytes")