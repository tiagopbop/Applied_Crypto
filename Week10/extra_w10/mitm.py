from pwn import *

# Modify config files to redirect connections
with open("config_alice", "w") as f:
    f.write("localhost\n")
    f.write("5078\n")

with open("config_bob", "w") as f:
    f.write("localhost\n")
    f.write("5077\n")

# Diffie-Hellman parameters
g = 2
p = 7853799659

# Generate MITM secrets
m1 = random.randint(1, p)
m2 = random.randint(1, p)

gm1 = pow(g, m1, p)
gm2 = pow(g, m2, p)

# Set up listeners
listener_fake_alice = listen(5077)
listener_fake_bob = listen(5078)

# Wait for connections
conn_from_bob = listener_fake_alice.wait_for_connection()
conn_to_alice_listener = remote("localhost", 5075)
conn_from_alice = listener_fake_bob.wait_for_connection()
conn_to_bob_listener = remote("localhost", 5076)

# Intercept Diffie-Hellman exchange
gy_from_bob = int.from_bytes(conn_from_bob.recvline()[:-1], "little")
print("Received GY from Bob:", gy_from_bob)

conn_to_alice_listener.sendline(gm1.to_bytes(8, "little"))

gx_from_alice = int.from_bytes(conn_from_alice.recvline()[:-1], "little")
print("Received GX from Alice:", gx_from_alice)

conn_to_bob_listener.sendline(gm2.to_bytes(8, "little"))

# Calculate secrets
secret_with_alice = pow(gx_from_alice, m1, p)
secret_with_bob = pow(gy_from_bob, m2, p)

print("Secret shared with Alice:", secret_with_alice)
print("Secret shared with Bob:", secret_with_bob)

# Cleanup
conn_from_alice.close()
conn_from_bob.close()
conn_to_alice_listener.close()
conn_to_bob_listener.close()
listener_fake_alice.close()
listener_fake_bob.close()