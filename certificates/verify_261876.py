"""Exact finite disproofs of OeisA261876.conjecture_3. Run with Python 3.9+."""
from math import isqrt

def divisor_sum(n):
    return sum(d + (n // d if d*d != n else 0)
               for d in range(1, isqrt(n)+1) if n%d == 0)

def verify(coefficients, n):
    c1, c2, c3 = coefficients
    pairs = {}
    for x in range(isqrt(n)+1):
        for y in range(isqrt(n-x*x)+1):
            pairs.setdefault(x*x+y*y, []).append((x,y))
    total = 0
    for s, left in pairs.items():
        right = pairs.get(n-s, [])
        for x,y in left:
            for z,w in right:
                total += 1
                v = x*y*(c1*x*x+c2*y*y+c3*z*z)
                if isqrt(v)**2 == v:
                    raise ValueError(f"{n} has a witness {(x,y,z,w)}")
    if n%8 != 7 or 2*total != divisor_sum(n):
        raise ValueError("Unexpected count of ordered nonnegative representations")
    print(f"{coefficients}, n={n}: {total} ordered decompositions, 0 square hits")

if __name__ == "__main__":
    for n in (56271,80519,867711):
        verify((42,98,14),n)
    verify((18,38,18),822335)
