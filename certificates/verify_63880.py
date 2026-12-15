"""Interval exclusion for A063880. Pure Python 3.10+, exact rational arithmetic.

An exponent cap C represents 2,3,...,C-1 separately and ALL e >= C
by one rigorous interval. No prime cutoff is assumed.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt


@lru_cache(None)
def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


@lru_cache(None)
def f(p, e):
    return F(p**(e + 1) - 1, (p - 1)*(p**e + 1))


@lru_cache(None)
def limit(p):
    return F(p, p - 1)


def exclude(k, prev, lo, hi, cap):
    """Exclude products with k further increasing odd prime bases above prev.

    If lo < hi the upper bound is strict. Return the number of tested
    prime/exponent intervals. Any unclassified interval raises an error.
    """
    if not 0 < lo <= hi < 2:
        raise ArithmeticError(("invalid prefix", k, prev, lo, hi))
    count = 0
    p = prev + 2
    if k == 1:
        # Last factor must obey p - 1 < 1/(f(p,e)-1) < p + 1.
        p = max(p, int(lo/(2-lo)))
        p += 1 - p % 2
    while hi * limit(p)**k > 2:
        if prime(p):
            for e in range(2, cap + 1):
                count += 1
                low = lo * f(p, e)
                high = hi * (limit(p) if e == cap else f(p, e))
                if k == 1:
                    if low > 2:
                        break
                    if high < 2 or (high == 2 and low < high):
                        continue
                    raise ArithmeticError(("unresolved last factor", p, e, low, high))
                if low >= 2:
                    break
                if high * limit(p + 2)**(k - 1) <= 2:
                    continue
                count += exclude(k-1, p, low, high, cap)
        p += 2
    return count


if __name__ == "__main__":
    for k in range(1, 5):
        total = exclude(k, 1, F(1), F(1), 14)
        print(f"Odd support of size {k}: excluded, {total} intervals")
    for a in range(2, 6):
        total = exclude(2, 1, f(2, a), f(2, a), 4)
        print(f"2^{a} times two odd powers: excluded, {total} intervals")
