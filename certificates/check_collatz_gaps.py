"""Recompute finite ingredients of two deductions for A153330.

All comparisons are exact. No finite calculation here substitutes for
the uniform analytic estimate in https://hexagonmath.org/pdf/2611.00033v1 .
Run with python3 check_collatz_gaps.py.
"""

from array import array
from bisect import bisect_left
from fractions import Fraction


def rounded_count():
    """Recompute the weighted sum in equation (164), using eighths as units.

    Each key indexes a surviving rounded trajectory by the current upper
    bound and the number of odd inputs, truncated at the required 38.
    The values count parity strings with these two statistics.
    """
    grid = [h << j for j in range(21) for h in range(64, 128)]
    overflow = len(grid)
    inc = [bisect_left(grid, (3 * (s + 8) + 1) // 2) for s in grid] + [overflow]
    half = [i - 64 for i in range(overflow)] + [overflow]
    paths = {(inc[0], 1): 1}
    weighted = 0
    for m in range(1, 1001):
        if m >= 61:
            count = sum(x for (_, k), x in paths.items() if k == 38)
            if m == 61:
                assert count == 9397196782201115
            weighted += count << (1000 - m)
        if m == 1000:
            break
        nxt = {}
        for (i, k), x in paths.items():
            odd = (inc[i], min(k + 1, 38))
            nxt[odd] = nxt.get(odd, 0) + x
            if half[i] >= 0:
                even = (half[i], k)
                nxt[even] = nxt.get(even, 0) + x
        paths = nxt
    assert weighted * 32 < 3 * (1 << 1000)
    print("Equation (164), floor of weighted sum times 10^30:", (weighted * 10**30) >> 1000)
    print("Equation (164), weighted sum < 3/32: verified")


def low_record():
    """Lower M from 2^32 to 2^20 and verify a sufficient residue record."""
    m = 1 << 20
    assert (Fraction(9, 50) + Fraction(2456, m)) / 3 < Fraction(61, 1000)
    evens = array("H", [0]) * m
    odds = array("H", [0]) * m
    max_num, max_den = 1 << 61, 3**32 * 993
    for n in range(2, m):
        e, o, t = 0, 0, n
        while t >= n:
            assert e + o < 10000
            if t % 2:
                t = 3 * t + 1
                o += 1
            else:
                t //= 2
                e += 1
        e += evens[t]
        o += odds[t]
        evens[n], odds[n] = e, o
        assert (max_den << e) <= max_num * n * 3**o
    assert (evens[993], odds[993]) == (61, 32)
    print("Sufficient residue record for 1 <= n < 2^20: verified")


def check_pairs():
    """Compare the unaccelerated map with the first-arrival residue bound."""
    seen = {1: (0, 0)}

    def counts(t):
        pending = []
        while t not in seen:
            pending.append(t)
            assert len(pending) < 10000
            t = t // 2 if t % 2 == 0 else 3 * t + 1
        e, o = seen[t]
        for x in reversed(pending):
            e += int(x % 2 == 0)
            o += x % 2
            seen[x] = e, o
        return e, o

    e, o = counts(993)
    r = Fraction(2**e, 993 * 3**o)
    a = Fraction(61, 1000)
    b = Fraction(1331964, 10**6)
    assert r * (1 + a + a**2 / 2 + a**3 / (6 * (1 - a / 4))) < b < Fraction(4, 3)
    print("Equation (165), rational upper bound < 1.331964: verified")
    assert b * Fraction(974, 973) < Fraction(4, 3)
    # Extra finite cases in the individual-residue deduction.
    assert [sum(counts(i + 1)) - sum(counts(i)) for i in range(1, 19)] == [
        1, 6, -5, 3, 3, 8, -13, 16, -13, 8, -5, 0, 8, 0, -13, 8, 8, 0
    ]
    assert counts(19)[1] > 4
    for v, q in [(1, 0), (6, 2), (16, 6)]:
        assert Fraction(2**v, 6**q) > Fraction(80, 57)
        assert Fraction(2**v, 6**(q+1)) < Fraction(3, 4)
    for p in range(4):
        bound = 1 + sum(bin(3**i).count("1") for i in range(p + 1))
        for t in range(2, bound + 1):
            if (2**t + 1) % (3**p):
                continue
            m = (2**t + 1) // (3**p)
            for j in {p, max(p - 1, 0)}:
                n = (m << j) - 1
                assert n < 19 or counts(m)[1] != p + 1
    print("Individual-residue argument, all small cases: verified")
    exceptional = {}
    for n in range(1, 39999):
        e, o = counts(n)
        f, p = counts(n + 1)
        v, d = (f + p) - (e + o), p - o
        ratio = Fraction(2) ** v / Fraction(6) ** d
        if not Fraction(3, 4) < ratio < Fraction(4, 3):
            exceptional[n] = v
        else:
            assert 3 * 6 ** abs(d) < 4 * 2 ** abs(v)
            assert 3 * 2 ** abs(v) < 4 * 6 ** abs(d)
    assert exceptional == {1: 1, 2: 6, 4: 3, 5: 3, 8: 16}
    print("Adjacent pairs 1 <= n < 39999, exceptions n -> v:", exceptional)


def check_table():
    assert 3 * 6**11 > 4 * 2**27
    admitted = {}
    for k in range(28):
        for d in range(11):
            if 3 * 6**d < 4 * 2**k and 3 * 2**k < 4 * 6**d:
                assert k not in {1, 3, 6, 16}
                y = 2 * k % 5
                x = (k - 8 * y) // 5
                assert x >= 0 and k == 5 * x + 8 * y
                admitted[d] = (k, x, y)
    print("Strict band, d -> (k, x, y):", admitted)
    for k in range(28, 33):
        assert any(k == 5*x + 8*y for x in range(7) for y in range(5))
    print("Inductive bases 28 through 32: verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that all exact checks are enabled.")
    rounded_count()
    low_record()
    check_pairs()
    check_table()
