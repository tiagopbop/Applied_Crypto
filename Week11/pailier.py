import random
from Crypto.Util import number

def genPrivate(sz):
    p = number.getPrime(sz)
    q = number.getPrime(sz)
    n = p * q
    return (n, p, q)

def voteYes(fileName, n):
    g = n + 1
    r = random.randint(1, n-1)
    c = (pow(g, 1, n**2) * pow(r, n, n**2)) % (n**2)
    with open(fileName, "a") as f:
        f.write(str(c) + "\n")

def voteNo(fileName, n):
    g = n + 1
    r = random.randint(1, n-1)
    c = pow(r, n, n**2)
    with open(fileName, "a") as f:
        f.write(str(c) + "\n")

def getResults(fileName, n, phi):
    total_cipher = 1
    n_sq = n**2
    
    with open(fileName, "r") as f:
        for line in f:
            if line.strip():
                total_cipher = (total_cipher * int(line.strip())) % n_sq
    
    def L(u, n):
        return (u - 1) // n

    numerator = L(pow(total_cipher, phi, n_sq), n)
    denominator = L(pow(n + 1, phi, n_sq), n)
    
    inv_den = pow(denominator, -1, n)
    total_votes = (numerator * inv_den) % n
    
    print(f"Total 'Yes' votes: {total_votes}")
