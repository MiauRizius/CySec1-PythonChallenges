def compute_d(p: int, q: int, e: int) -> int:
    if not (is_prime(p) and is_prime(q)): raise ValueError("p and q need to be prime")
    if gcd(e, totient(p,q))[0] != 1: raise ValueError("e and phi(N) need to be coprime,")
    pass


def is_prime(n: int) -> bool:
    if n <= 1: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

# If someone has to read this please forgive me for the following :sob: :pray:
# Return values:
# idx 0 := gcd
# idx 1 := koeff1
# idx 2 := koeff2
def gcd(n: int, m: int) -> tuple[int, int, int]:
    eq = []
    q, r = 0, 0
    while m != 0:
        q = n // m
        r = n % m
        # equation: n = q * m + r
        # flipped: r = n - (q * m)
        eq.append((r,n,q,m)) # add numbers as tuple to equations
        n = m
        m = r
    eq.remove(eq[len(eq)-1]) # remove last eq cuz we don't need it for further computations (hopefully)

    latest_eq = None # Format: n, x, m, y

    for idx, el in enumerate(eq[::-1]):
        print(el)
        latest_eq =


def totient(p: int, q: int) -> int:
    return (p-1)*(q-1)


def main() -> None:

    print(gcd(1337,24840))

    return
    # Valid inputs
    assert compute_d(3, 5, 3) == 3
    assert compute_d(5, 11, 3) == 27
    assert compute_d(7, 11, 7) == 43
    assert compute_d(13, 17, 5) == 77
    assert compute_d(17, 19, 5) == 173
    assert compute_d(23, 29, 3) == 215
    assert compute_d(31, 37, 7) == 463
    assert compute_d(61, 53, 17) == 413
    assert compute_d(101, 103, 7) == 2911

    # Invalid p or q (not prime)
    try:
        compute_d(4, 5, 3)
        assert False
    except ValueError as e:
        assert str(e) == "p and q need to be prime"

    try:
        compute_d(3, 9, 5)
        assert False
    except ValueError as e:
        assert str(e) == "p and q need to be prime"

    try:
        compute_d(1, 7, 3)
        assert False
    except ValueError as e:
        assert str(e) == "p and q need to be prime"

    # Invalid e (not coprime to phi(N))
    try:
        compute_d(5, 11, 2)
        assert False
    except ValueError as e:
        assert str(e) == "e and phi(N) need to be coprime."

    try:
        compute_d(7, 11, 10)
        assert False
    except ValueError as e:
        assert str(e) == "e and phi(N) need to be coprime."

    try:
        compute_d(13, 17, 8)
        assert False
    except ValueError as e:
        assert str(e) == "e and phi(N) need to be coprime."


if __name__ == '__main__':
    main()