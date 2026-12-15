"""Independent exact check of the three possible odd supports for A245212.

Run with Python 3.10 or later. No assumptions on upper exponent limits.

In the notation of WeightedDifference.md, write u_p = x_p/(p-1) and L = 2/R.
For each ordering i,j,k of the primes take respective exponents a <= b <= c.
Then 0 < x_p < 1/(e_p+1) <= 1/2. The normalized equality would give

  1-L = 1 - product(1-u_p) - product(x_p) < sum(1/(p-1))/(a+1).

Knowing a, put A=1-u_i. The denominator of A in lowest terms is divisible
by i^(a+1), whereas that of L divides ijk, so D=A-L is nonzero. Also

  |D| = |A(u_j + u_k - u_j u_k) - x_i x_j x_k|
      < (1/(j-1) + 1/(k-1) + 1/4)/(b+1).

These two bounds give finite loops over a and b. The equality is linear
in x_k. A root with an exponent c >= b must lie in (0,x_k(b)], since
x_k decreases as the average of a strictly decreasing geometric sequence
times (1-1/k). Its reduced denominator is divisible by k^(c+1), bounding c.
The final fallback tests the full divisor-sum identity with integers.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from math import ceil, prod


@lru_cache(maxsize=None)
def coordinate(p, e):
    power = p ** (e + 1)
    return Q(power - 1, (e + 1) * power)


def sigma(p, e):
    return (p ** (e + 1) - 1) // (p - 1)


def weighted_sum(p, e):
    return ((e + 1) * p ** (e + 2) - (e + 2) * p ** (e + 1) + 1) // (p - 1) ** 2


def check(primes):
    target = 2 * prod(Q(p - 1, p) for p in primes)
    assert 0 < target < 1
    # The largest integer e satisfying e+1 < X equals ceil(X)-2.
    max_a = ceil(sum(Q(1, p - 1) for p in primes) / (1 - target)) - 2
    counts = Counter()
    largest_b = 0

    for i, j, k in permutations(primes):
        for a in range(1, max_a + 1):
            xi = coordinate(i, a)
            first = 1 - xi / (i - 1)
            gap = first - target
            assert gap != 0
            max_b = ceil((Q(1, j - 1) + Q(1, k - 1) + Q(1, 4)) / abs(gap)) - 2
            largest_b = max(largest_b, max_b)
            for b in range(a, max_b + 1):
                counts['pairs'] += 1
                xj = coordinate(j, b)
                prefix = first * (1 - xj / (j - 1))
                coefficient = prefix / (k - 1) - xi * xj
                if coefficient == 0:
                    assert prefix != target, ('unresolved constant equation', i, j, k, a, b)
                    continue
                root = (prefix - target) / coefficient
                if not 0 < root <= coordinate(k, b):
                    continue
                counts['in_range'] += 1
                denominator = root.denominator
                valuation = 0
                while denominator % k == 0:
                    valuation += 1
                    denominator //= k
                for c in range(b, valuation):
                    counts['direct_tests'] += 1
                    total = (weighted_sum(i, a) * weighted_sum(j, b) * weighted_sum(k, c)
                             + sigma(i, a) * sigma(j, b) * sigma(k, c))
                    assert total != 2 * (a + 1) * (b + 1) * (c + 1) * i**a * j**b * k**c, (
                        'solution', i, j, k, a, b, c)
    print(f"{primes} max a={max_a} max b={largest_b} ordered pairs={counts['pairs']} "
          f"in-range roots={counts['in_range']} direct tests={counts['direct_tests']} solutions=0")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    for last in (7, 11, 13):
        check((3, 5, last))
