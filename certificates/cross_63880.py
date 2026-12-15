"""Second check for odd A063880 cores using fractions and a last-base binary search."""
from fractions import Fraction
from functools import lru_cache
from math import prod
from sympy import nextprime


@lru_cache(maxsize=16384)
def value(p, e):
    if e == 0:
        return Fraction(p,p-1)
    return Fraction(sum(p**i for i in range(e+1)),p**e+1)


def ceiling(p, k):
    return prod(value(p+2*i,0) for i in range(k))


def visit(bases, windows, k):
    # Each window is either a singleton (m,m) or a tail (m,0).
    global checked
    checked += 1
    lower = prod(value(p,m) for p,(m,_) in zip(bases,windows))
    if lower > 2 or (lower == 2 and k):
        return
    if lower == 2:
        raise ArithmeticError(("solution",bases,windows))
    upper = prod(value(p,n) for p,(_,n) in zip(bases,windows))
    if not k and upper <= 2:
        return
    if k and upper < 2:
        start = bases[-1]+2 if bases else 3
        if k == 1:
            low,high = start,start
            while lower*value(high,2) > 2:
                high *= 2
            while low < high:
                mid = (low+high)//2
                if lower*value(mid,2) <= 2:
                    high = mid
                else:
                    low = mid+1
            start = low + (low%2 == 0)
        if upper*ceiling(start,k) <= 2:
            return
        if upper*ceiling(start+20,k) <= 2 or 4*(2-upper) >= 3*(2-lower):
            p = start
            while upper*ceiling(p,k) > 2:
                # The last base need only be odd. Earlier bases run over primes.
                if k == 1 or nextprime(p-1) == p:
                    for case in [(2,2),(3,0)]:
                        visit(bases+[p],windows+[case],k-1)
                p += 2
            return
    gaps = [(value(p,0)-value(p,m),i)
            for i,(p,(m,n)) in enumerate(zip(bases,windows)) if n == 0]
    _,i = max(gaps)
    m = windows[i][0]
    for part in [(m,m),(m+1,0)]:
        visit(bases,windows[:i]+[part]+windows[i+1:],k)


if __name__ == "__main__":
    for length in range(1,6):
        checked = 0
        visit([],[],length)
        print(f"Odd support of size {length} excluded in {checked} calls.",flush=True)
