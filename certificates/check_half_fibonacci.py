"""Finite consistency checks for the block formulas in HalfFibonacci.md.

The exact integer inequalities at the end certify the printed decimal
lower bound. The recurrence tests below are finite checks of the proof.
"""
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def half(x):
    return x if x % 2 else x // 2


# Track the recurrence in the statement, independently of the block update.
a, b = 1, 3
r, u, e = 2, 3, 2
odd_count = 2
gaps = []
power_blocks = []
for j in range(50_000):
    assert half(b) == u
    assert u % 2 == 1 and e % 2 == 0 and 6*e <= 7*u and u <= 2*e
    k = (e & -e).bit_length() - 1
    delta = (e >> k) * (-1 if k % 2 else 1)
    if e == 1 << k:
        power_blocks.append(r + k + 2)
    for i in range(k + 2):
        a, b = b, half(a) + half(b)
        if i == 0:
            assert b == 2*e and odd_count + b % 2 == 2*j + 2
        if abs(a - b) == 1:
            gaps.append(r + i - 1)
        if i == 2:
            assert odd_count + b % 2 == 2*j + 4
        odd_count += b % 2
    new_u = u + (5*e - 2*delta)//3
    new_e = u + (5*e + delta)//3
    assert 2*e < new_e < 4*e
    assert new_e - new_u == delta and 3*(new_e - u) == 5*e + delta
    r, u, e = r + k + 2, new_u, new_e
assert gaps == [1, 2] + [n for n in power_blocks if n < r - 1]
print("Blocks checked:", j + 1)
print("Indices below", r - 1, "with unit gap:", gaps)

# mu = (5 + sqrt(33))/4 > 268614/100000.
p, q = 268614, 100000
assert (4*p - 5*q)**2 < 33*q*q
assert p**2000 > 2**2851 * q**2000
assert 1 - 2/(3 + Fraction(2851, 2000)) > Fraction(54807, 100000)
print("Strict lower bound 0.54807 certified by integer inequalities.")
