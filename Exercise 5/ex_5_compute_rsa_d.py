def compute_d(p: int, q: int, e: int) -> int:
    if not (is_prime(p) and is_prime(q)): raise ValueError("p and q need to be prime")
    gcd_t = gcd(e, totient(p,q))
    if gcd_t[0] != 1: raise ValueError("e and phi(N) need to be coprime.")
    print(gcd_t)
    return gcd_t[1] % totient(p,q)
    pass


def is_prime(n: int) -> bool:
    if n <= 1: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

# If someone has to read this please forgive me for the following :sob: :pray:
# Return values:
# idx 0 := gcd
# idx 1 := inverse
def gcd(n: int, m: int) -> tuple[int, int] | None:
    old_n = n
    eq: list[tuple[int, int, int, int]] = []
    gcd_v: int = 0
    q, r = 0, 0
    while m != 0:
        q = n // m
        r = n % m
        # equation: n = q * m + r
        # flipped: r = n - (q * m)
        eq.append((r,n,q,m)) # add numbers as tuple to equations
        n = m
        m = r
        gcd_v = n
    eq.remove(eq[len(eq)-1]) # remove last eq cuz we don't need it for further computations (hopefully)

    latest_eq: tuple[int, int, int, int] = 0,0,0,0 # Format: n, x, m, y

    for idx, el in enumerate(eq[::-1]):
        if old_n == 1:
            return gcd_v, 1

        elip1 = None
        try:
            elip1 = eq[::-1][idx + 1]
        except Exception as e:
            return gcd_v, latest_eq[1]

        r0 = eq[::-1][0][0]

        # Debug
        # print(f"{idx}-el: {el}")
        # print(f"{idx}-idx+1: {eq[::-1][idx]}")
        # print(f"{idx}-elip1: {elip1}")

        # Actual Code
        if idx == 0:
            latest_eq = (
                elip1[1],  # n_{i+1}
                -el[2],  # -q_{i}
                elip1[3],
                el[2] * elip1[2] + 1
            )
        else:
            d: int = latest_eq[3]
            latest_eq = (
                elip1[1],
                d,
                elip1[3],
                (latest_eq[1]) - (d * elip1[2])
            )
        # print(f"{idx} {latest_eq}")
        if (latest_eq[0] * latest_eq[1] + latest_eq[2] * latest_eq[3]) != r0:
            raise ValueError(f"Equation is not right anymore. Index: {idx}")
    return None


def totient(p: int, q: int) -> int:
    return (p-1)*(q-1)