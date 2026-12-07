# Your task is to write a function called generate_keys,
# which takes as its arguments the prime p, the generator g and the random number x,
# that generates a ElGamal key pair. In case p is invalid, you should raise a ValueError 'Invalid prime!'.
# In case g is invalid, you should raise a ValueError 'Invalid generator!'.
# Otherwise you should return a tuple containing both the private and the public key ((p, g, x), (p, g, h)).

def generate_keys(p: int, g: int, x: int) -> tuple:
    if not is_prime(p): raise ValueError("Invalid prime!")

    ZstarP = []
    for i in range(1, p):
        if gcd(i, p) == 1:
            ZstarP.append(i)
        else: continue

    print(ZstarP)

    for el in ZstarP:
        found = False
        for i in range(1, p):
            if pow(g, i, p) == el: found = True
        if not found: raise ValueError("Invalid generator!")

    h = pow(g, x) % p
    return (p, g, x), (p, g, h)


def is_prime(n: int) -> bool:
    if n <= 1: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True


def gcd(n: int, m: int) -> int:
    while m != 0:
        r = n % m
        n = m
        m = r
    return n