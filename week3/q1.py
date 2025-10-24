import ciphersuite_aesnotrand as ciphersuite
from binascii import hexlify, unhexlify

key = ciphersuite.gen()
msg = 'Attack at dawn!!'
cph = ciphersuite.enc(key, bytearray(msg,'ascii'))

f = open("weak_ciphertext", "wb")
f.write(cph)
f.close()

## 
# Extend me to
# 1 - Read ciphertext
# 2 - Guess the key used
# 3 - Test the decryption
##

read_cipher = b""

f = open("weak_ciphertext", "rb")
read_cipher = f.read()
f.close()

found_key = None

msg = "Attack at dusk!!"

for offset in range(1, 4):  
    key_beg = b'\x00' * (ciphersuite.KEYLEN - offset)
    
    if offset == 1:
        for j in range(256):
            key = key_beg + bytes([j])
            cph = ciphersuite.enc(key, bytearray(msg,'ascii'))
            if cph == read_cipher:
                found_key = key
                break
    
    elif offset == 2:
        for j1 in range(256):
            for j2 in range(256):
                key = key_beg + bytes([j1, j2])
                cph = ciphersuite.enc(key, bytearray(msg,'ascii'))
                if cph == read_cipher:
                    found_key = key
                    break
    
    elif offset == 3:
        for j1 in range(256):
            for j2 in range(256):
                for j3 in range(256):
                    key = key_beg + bytes([j1, j2, j3])
                    cph = ciphersuite.enc(key, bytearray(msg,'ascii'))
                    if cph == read_cipher:
                        found_key = key
                        break

if found_key is not None:
    print(ciphersuite.dec(found_key, read_cipher))








