"""Exclude primitive A063880 solutions other than 108 up to a size bound."""
from math import isqrt, prod
from functools import lru_cache
import sys


def valuation(x):
    return (x & -x).bit_length() - 1


@lru_cache(None)
def exponent_sum(k, v):
    """Minimum total exponent for k odd primes with sum of v2(e+1) equal to v."""
    if formula:
        if v <= 2*k:
            return 2*k + v//2 + 3*(v%2)
        t, r = divmod(v, k)
        return (k+r)*2**t - k
    if k == 1:
        return least_exponent(v)
    return min(least_exponent(j)+exponent_sum(k-1,v-j) for j in range(v+1))


def least_exponent(j):
    return 2 if j == 0 else 5 if j == 1 else 2**j-1


@lru_cache(maxsize=8192)
def suffix_min(p, k, v):
    """Lower bound for the product, using consecutive odd integers as bases."""
    if k == 1:
        return pow_cap(p, least_exponent(v))
    return min(pow_cap(p, least_exponent(j))*suffix_min(p+2,k-1,v-j)
               for j in range(v+1))


def pow_cap(p, degree):
    if (p.bit_length()-1)*degree >= bound.bit_length():
        return bound+1
    return p**degree


@lru_cache(maxsize=16384)
def prime(p):
    return p >= 2 and all(p%i for i in range(2,isqrt(p)+1))


def visit(n, a, b, prev, k, v):
    global nodes, leaves
    nodes += 1
    if a >= 2*b:
        return
    # F(p,e)-1 > 1/(p+1) gives p > a/(2b-a)-1.
    p = max(prev+2, a//(2*b-a))
    p += 1 - p%2
    degree = exponent_sum(k,v)
    while n*pow_cap(p,degree) <= bound and a*p**k > 2*b*(p-1)**k:
        if not formula and k >= 3 and p < 150 and n*suffix_min(p,k,v) > bound:
            break
        if k == 1 or prime(p):
            z, e = p*p, 2
            while n*z <= bound:
                u, w = a*(p*z-1), b*(p-1)*(z+1)
                if u > 2*w or (u == 2*w and k > 1):
                    break
                val = valuation(e+1)
                if k == 1:
                    leaves += 1
                    if val == v and u == 2*w:
                        if not prime(p):
                            raise ArithmeticError(("composite last candidate",p))
                        solutions.add(n*z)
                elif val <= v and n*z*pow_cap(p+2,exponent_sum(k-1,v-val)) <= bound:
                    visit(n*z, u, w, p, k-1, v-val)
                z *= p
                e += 1
        p += 2


if __name__ == "__main__":
    if sys.argv[2:] not in ([],["--formula"]):
        raise ValueError("usage: python3 core_bound.py 30 [--formula]")
    formula = "--formula" in sys.argv[2:]
    bound = 10**int(sys.argv[1])
    if bound < 108:
        raise ValueError("Use a decimal exponent of at least 3.")
    solutions = set()
    k = 1
    while prod(3+2*i for i in range(k))**2 <= bound:
        nodes,leaves = 0,0
        visit(1,1,1,1,k,k+1)
        z = 4
        while z <= bound:
            visit(z,2*z-1,z+1,1,k,k+1)
            z *= 2
        print(f"{k} odd primes, {nodes} prefixes, {leaves} terminal tests.",flush=True)
        k += 1
    if solutions != {108}:
        raise ArithmeticError(solutions)
    print(f"Only primitive core up to {bound}: 108.")
