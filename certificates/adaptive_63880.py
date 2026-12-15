"""Adaptive interval certificate for A063880. Only Python integers are used."""
from math import isqrt
from collections import Counter


def sieve(size):
    table = bytearray([1])*size
    table[0:2] = b"\0\0"
    for p in range(2,isqrt(size-1)+1):
        if table[p]:
            table[p*p::p] = bytes(1+(size-1-p*p)//p)
    return table


small = sieve(4_000_000)


def prime(p):
    if p < len(small):
        return small[p]
    return all(p % d for d in range(2, isqrt(p) + 1))


def factor(p, e):
    """Positive exponent means exact. Negative -e represents all exponents >= e."""
    z = p**abs(e)
    a, b = p*z - 1, (p-1)*(z+1)
    if e < 0:
        return a, b, p, p-1
    return a, b, a, b


def check(k, prefix=(), a=1, b=1, c=1, d=1):
    """The prefix quotient is in [a/b,c/d], strict at the top if not exact."""
    counts["boxes"] += 1
    if a >= 2*b:
        if not k and a == 2*b:
            raise ArithmeticError(("solution", prefix))
        return
    if not k and c <= 2*d:
        return
    if k and c < 2*d:
        p = prefix[-1][0]+2 if prefix and prefix[-1][0]>2 else 3
        p = max(p, a//(2*b-a))
        p += 1 - p % 2
        if (k == 1 and (2*d-1)//(2*d-c) - p <= 8) or (
                k >= 2 and 2*b*(2*d-c) >= d*(2*b-a)):
            while c*p**k > 2*d*(p-1)**k:
                counts["candidates"] += 1
                if k == 1 or prime(p):
                    # A superset of the possible last bases suffices.
                    u,v,w,x = factor(p, -2)
                    check(k-1, prefix+((p,-2),), a*u, b*v, c*w, d*x)
                p += 2
            return
    # Split a tail e >= m into e = m and e >= m+1.
    counts["splits"] += 1
    i = min((i for i,(p,e) in enumerate(prefix) if e<0),
            key=lambda i: prefix[i][0]**(-prefix[i][1]))
    p,e = prefix[i]
    u,v,w,x = factor(p,e)
    for t in (-e,e-1):
        m,n,r,s = factor(p,t)
        check(k, prefix[:i]+((p,t),)+prefix[i+1:],
              a//u*m, b//v*n, c//w*r, d//x*s)


def exclude(k, e=0):
    global counts
    counts = Counter()
    if e:
        check(k, ((2,e),), *factor(2,e))
    else:
        check(k)
    print(f"{e} | {k} | {counts['boxes']} | {counts['splits']} | {counts['candidates']}",flush=True)


if __name__ == "__main__":
    # A positive control must recover 2^2 * 3^3.
    counts = Counter()
    try:
        check(1, ((2,2),), *factor(2,2))
    except ArithmeticError as error:
        if error.args != (("solution", ((2,2),(3,-3))),):
            raise
    else:
        raise ArithmeticError("missed 108")
    print("Positive control recovered 108.")
    print("v2 | odd primes | excluded boxes visited | tail splits | base candidates")
    for k in range(1,6):
        exclude(k)
    for e in range(2,12):
        exclude(3,e)
    for e in (2,3):
        exclude(4,e)
    print("All indicated cases excluded.")
