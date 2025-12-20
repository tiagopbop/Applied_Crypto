import random

def recover_secret(shares):
    secret = 0.0
    
    for j in range(len(shares)):
        xj, yj = shares[j]
        
        numerator = 1
        denominator = 1
        
        for i in range(len(shares)):
            if i == j:
                continue 
            
            xi, yi = shares[i]
            
            numerator *= (0 - xi)
            denominator *= (xj - xi)
        
        secret += yj * (numerator / denominator)
    
    return int(round(secret))

def share_secret(secret_x):
    a1 = random.randint(1, 1000)
    a2 = random.randint(1, 1000)
    
    shares = []
    
    for z in range(1, 5):
        val = (a2 * (z**2)) + (a1 * z) + secret_x
        shares.append((z, val))
        
    return shares

secret = 100
x_shares = share_secret(secret)

print(f"\nSecret: {secret}")
print("Generated Shares:")
for s in x_shares:
    print(f"Share {s[0]}: {s}")

secret = 550
y_shares = share_secret(secret)

print(f"\nSecret: {secret}")
print("Generated Shares:")
for s in y_shares:
    print(f"Share {s[0]}: {s}")

print("Z shares:") 
z_shares = [(bx[0], bx[1] + by[1]) for bx, by in zip(x_shares, y_shares)]
print(z_shares)
print("Final secret: " + str(recover_secret(z_shares)))

