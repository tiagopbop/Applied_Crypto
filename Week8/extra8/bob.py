import socket
import hmac
import hashlib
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

print("Bob: Keys loaded successfully")

# Initialize sequence number
expected_seq = 0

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

# Start server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 9999))
server.listen(1)
print("Bob: Waiting for Alice to connect...")

conn, addr = server.accept()
print(f"Bob: Alice connected from {addr}")

# Sequence number for sent messages
send_seq = 0

try:
    # Message 1: Receive "Hello Bob" from Alice
    msg_len = int.from_bytes(conn.recv(4), 'big')
    nonce = conn.recv(16)
    ciphertext = conn.recv(msg_len)
    received_mac = conn.recv(32)
    seq_num = int.from_bytes(conn.recv(4), 'big')
    
    message = decrypt_and_verify(ciphertext, nonce, received_mac, seq_num)
    print(f"Bob received: {message}")
    
    # Message 2: Send "Hello Alice" to Alice
    response = "Hello Alice"
    nonce, ciphertext, mac = encrypt_and_mac(response, send_seq)
    
    conn.send(len(ciphertext).to_bytes(4, 'big'))
    conn.send(nonce)
    conn.send(ciphertext)
    conn.send(mac)
    conn.send(send_seq.to_bytes(4, 'big'))
    send_seq += 1
    print(f"Bob sent: {response}")
    
    # Message 3: Receive "I would like to have dinner" from Alice
    msg_len = int.from_bytes(conn.recv(4), 'big')
    nonce = conn.recv(16)
    ciphertext = conn.recv(msg_len)
    received_mac = conn.recv(32)
    seq_num = int.from_bytes(conn.recv(4), 'big')
    
    message = decrypt_and_verify(ciphertext, nonce, received_mac, seq_num)
    print(f"Bob received: {message}")
    
    # Message 4: Send "Me too. Same time, same place?" to Alice
    response = "Me too. Same time, same place?"
    nonce, ciphertext, mac = encrypt_and_mac(response, send_seq)
    
    conn.send(len(ciphertext).to_bytes(4, 'big'))
    conn.send(nonce)
    conn.send(ciphertext)
    conn.send(mac)
    conn.send(send_seq.to_bytes(4, 'big'))
    send_seq += 1
    print(f"Bob sent: {response}")
    
    # Message 5: Receive "Sure!" from Alice
    msg_len = int.from_bytes(conn.recv(4), 'big')
    nonce = conn.recv(16)
    ciphertext = conn.recv(msg_len)
    received_mac = conn.recv(32)
    seq_num = int.from_bytes(conn.recv(4), 'big')
    
    message = decrypt_and_verify(ciphertext, nonce, received_mac, seq_num)
    print(f"Bob received: {message}")
    
    print("\nBob: All messages exchanged successfully!")

except Exception as e:
    print(f"Bob: Error - {e}")

finally:
    conn.close()
    server.close()