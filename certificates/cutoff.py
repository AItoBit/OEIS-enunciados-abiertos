"""Sharpness for the consecutive-order exclusion in 3 <= k <= 10**9.

Use together with consecutive_sieve.cpp. This independent small test checks
actual primes by trial division and records each split or proper factor.
"""

from math import isqrt


def factor(n):
    if n < 2:
        raise ValueError(n)
    if n % 2 == 0:
        return 2
    for d in range(3, isqrt(n)+1, 2):
        if n % d == 0:
            return d
    return n


def value(k, n, x):
    y = n - x
    return ((k-2)*x*x - (k-4)*x + (k-1)*y*y - (k-3)*y) // 2


def witness(k, n):
    for x in range(1, n):
        p = value(k, n, x)
        if factor(p) == p:
            return x
    raise AssertionError((k, n))


for k, bound in [(3, 32), (39, 32), (99, 32), (32158935, 31)]:
    print(f"k={k}, witnesses x for n=2 to {bound}:",
          *(witness(k, n) for n in range(2, bound+1)))

factors = []
for x in range(1, 32):
    v = value(32158935, 32, x)
    d = factor(v)
    if not (1 < d < v and v % d == 0):
        raise AssertionError((x, v, d))
    factors.append(d)
print("k=32158935, n=32, proper factors for x=1 to 31:", *factors)
