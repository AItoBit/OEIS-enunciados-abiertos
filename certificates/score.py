"""Reproduce the witness for OeisA92243.conjecture1 using two exact prime sieves.

Only the Python standard library is needed (Python 3.10+).
Earlier Lean proof credited to VinnyMo by https://lefttosolve.com/p/OeisA92243.conjecture1.
"""
from itertools import compress, pairwise
from math import isqrt


def by_eratosthenes(limit):
    flags = bytearray(b'\x01') * (limit + 1)
    flags[:2] = b'\x00\x00'
    for k in range(2, isqrt(limit) + 1):
        if flags[k]:
            flags[k*k::k] = b'\x00' * (1 + (limit-k*k)//k)
    return list(compress(range(limit + 1), flags))


def by_euler(limit):
    composite = bytearray(limit + 1)
    primes = []
    for i in range(2, limit + 1):
        if not composite[i]:
            primes.append(i)
        for p in primes:
            if i * p > limit:
                break
            composite[i*p] = 1
            if i % p == 0:
                break
    return primes


def tally(primes):
    gaps = [b-a for a, b in pairwise(primes)]
    up = down = ties = 0
    for n, (x, y) in enumerate(pairwise(gaps), 2):
        if x < y:
            up += 1
        elif x > y:
            down += 1
        else:
            ties += 1
        if n > 250000 and up > down:
            return n, primes[n], up, down, ties
    raise AssertionError("No witness in supplied prime range")


if __name__ == '__main__':
    limit = 3666581
    primes = by_eratosthenes(limit)
    assert primes == by_euler(limit)
    n, p_n, up, down, ties = tally(primes)
    assert (n, p_n, up, down, ties) == (261150, 3666581, 126044, 126043, 9062)
    assert up + down + ties == n - 1
    # Direct second computation, following the original definition.
    score = 0
    for k in range(2, n + 1):
        change = primes[k] - 2*primes[k-1] + primes[k-2]
        score += (change > 0) - (change < 0)
    assert score == up - down == 1
    print(f"A092243({n}) = {score}, p[{n}] = {p_n}, {up} rises, {down} falls, {ties} ties")
