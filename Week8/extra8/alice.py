import socket
import hmac
import hashlib
import time
try:
    from Crypto.Cipher import AES
    from Crypto.Util import Counter
except ImportError:
    from Cryptodome.Cipher import AES
    from Cryptodome.Util import Counter

# Read the pre-shared keys
with open('pw', 'rb') as f:
    encryption_key = f.read(16)
    mac_key = f.read(32)

print("Alice: Keys loaded successfully")

# Initialize sequence number
expected_seq = 0

def encrypt_and_mac(plaintext, seq_num):
    """Encrypt message and compute HMAC"""
    # Generate random nonce for CTR mode
    import os
    nonce = os.urandom(16)
    
    # Encrypt using AES-CTR
    ctr = Counter.new(128, initial_value=int.from_bytes(nonce, 'big'))
    cipher = AES.new(encryption_key, AES.MODE_CTR, counter=ctr)
    ciphertext = cipher.encrypt(plaintext.encode('utf-8'))
    
    # Compute HMAC over nonce + ciphertext + seq_num (Encrypt-then-MAC)
    data_to_mac = nonce + ciphertext + seq_num.to_bytes(4, 'big')
    mac = hmac.new(mac_key, data_to_mac, hashlib.sha256).digest()
    
    return nonce, ciphertext, mac

def decrypt_and_verify(ciphertext, nonce, received_mac, seq_num):
    """Decrypt message and verify HMAC"""
    global expected_seq
    
    # Check sequence number to prevent replay attacks
    if seq_num != expected_seq:
        raise ValueError(f"Invalid sequence number. Expected {expected_seq}, got {seq_num}")
    
    # Verify HMAC (Encrypt-then-MAC)
    # HMAC is computed over: nonce + ciphertext + seq_num
    data_to_mac = nonce + ciphertext + seq_num.to_bytes(4, 'big')
    computed_mac = hmac.new(mac_key, data_to_mac, hashlib.sha256).digest()
    
    if not hmac.compare_digest(computed_mac, received_mac):
        raise ValueError("HMAC verification failed!")
    
    # Decrypt using AES-CTR
    ctr = Counter.new(128, initial_value=int.from_bytes(nonce, 'big'))
    cipher = AES.new(encryption_key, AES.MODE_CTR, counter=ctr)
    plaintext = cipher.decrypt(ciphertext)
    
    # Increment expected sequence number
    expected_seq += 1
    
    return plaintext.decode('utf-8')

# Wait a bit for Bob to start listening
time.sleep(1)

# Connect to Bob
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 9999))
print("Alice: Connected to Bob")

# Sequence number for sent messages
send_seq = 0

try:
    # Message 1: Send "Hello Bob" to Bob
    message = "Hello Bob"
    nonce, ciphertext, mac = encrypt_and_mac(message, send_seq)
    
    # Send: length + nonce + ciphertext + mac + seq_num
    client.send(len(ciphertext).to_bytes(4, 'big'))
    client.send(nonce)
    client.send(ciphertext)
    client.send(mac)
    client.send(send_seq.to_bytes(4, 'big'))
    send_seq += 1
    print(f"Alice sent: {message}")
    
    # Message 2: Receive "Hello Alice" from Bob
    msg_len = int.from_bytes(client.recv(4), 'big')
    nonce = client.recv(16)
    ciphertext = client.recv(msg_len)
    received_mac = client.recv(32)
    seq_num = int.from_bytes(client.recv(4), 'big')
    
    response = decrypt_and_verify(ciphertext, nonce, received_mac, seq_num)
    print(f"Alice received: {response}")
    
    # Message 3: Send "I would like to have dinner" to Bob
    message = "I would like to have dinner"
    nonce, ciphertext, mac = encrypt_and_mac(message, send_seq)
    
    client.send(len(ciphertext).to_bytes(4, 'big'))
    client.send(nonce)
    client.send(ciphertext)
    client.send(mac)
    client.send(send_seq.to_bytes(4, 'big'))
    send_seq += 1
    print(f"Alice sent: {message}")
    
    # Message 4: Receive "Me too. Same time, same place?" from Bob
    msg_len = int.from_bytes(client.recv(4), 'big')
    nonce = client.recv(16)
    ciphertext = client.recv(msg_len)
    received_mac = client.recv(32)
    seq_num = int.from_bytes(client.recv(4), 'big')
    
    response = decrypt_and_verify(ciphertext, nonce, received_mac, seq_num)
    print(f"Alice received: {response}")
    
    # Message 5: Send "Sure!" to Bob
    message = "Sure!"
    nonce, ciphertext, mac = encrypt_and_mac(message, send_seq)
    
    client.send(len(ciphertext).to_bytes(4, 'big'))
    client.send(nonce)
    client.send(ciphertext)
    client.send(mac)
    client.send(send_seq.to_bytes(4, 'big'))
    send_seq += 1
    print(f"Alice sent: {message}")
    
    print("\nAlice: All messages exchanged successfully!")

except Exception as e:
    print(f"Alice: Error - {e}")

finally:
    client.close()