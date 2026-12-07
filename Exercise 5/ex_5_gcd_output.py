def gcd_output(n: int, m: int) -> list[str]:
    eq: list[tuple[int, int, int, int]] = []
    while m != 0:
        q = n // m
        r = n % m
        # equation: n = q * m + r
        # flipped: r = n - (q * m)
        eq.append((r, n, q, m))  # add numbers as tuple to equations
        n = m
        m = r

    re: list[str] = []
    for el in eq:
        if el[1] == el[2]:
            break
        re.append(f"{el[1]} = {el[2]} * {el[3]} + {el[0]}")

    return re

if __name__ == '__main__':
    assert gcd_output(11, 7) == ['11 = 1 * 7 + 4', '7 = 1 * 4 + 3', '4 = 1 * 3 + 1']
    assert gcd_output(86265, 28137) == ['86265 = 3 * 28137 + 1854', '28137 = 15 * 1854 + 327', '1854 = 5 * 327 + 219', '327 = 1 * 219 + 108', '219 = 2 * 108 + 3', '108 = 36 * 3 + 0']
    assert gcd_output( 48216, 8512) == ['48216 = 5 * 8512 + 5656', '8512 = 1 * 5656 + 2856', '5656 = 1 * 2856 + 2800', '2856 = 1 * 2800 + 56', '2800 = 50 * 56 + 0']
