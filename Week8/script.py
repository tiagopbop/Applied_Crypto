import random, math

def isprime(n):
    if n < 2: return False
    for i in range(2, int(math.sqrt(n))+1):
        if n % i == 0: return False
    return True

def gen_prime(bits=16):
    while True:
        x = random.getrandbits(bits)
        if isprime(x): return x

def mod_inverse(a, m):
    m0, x0, x1 = m, 0, 1
    while a > 1:
        q = a // m
        a, m = m, a % m
        x0, x1 = x1 - q*x0, x0
    return x1+m0 if x1 < 0 else x1

def gen_keys(bits=16):
    p, q = gen_prime(bits), gen_prime(bits)
    n, phi = p*q, (p-1)*(q-1)
    e = 65537 if math.gcd(65537, phi)==1 else 3
    d = mod_inverse(e, phi)
    return (e,n), (d,n)

def encrypt(m, pub): e,n=pub; return pow(m,e,n)
def decrypt(c, priv): d,n=priv; return pow(c,d,n)

if __name__=="__main__":
    pub, priv = gen_keys(16)
    msg = 12345
    c = encrypt(msg, pub)
    print("cipher:", c)
    print("decrypted:", decrypt(c, priv))
