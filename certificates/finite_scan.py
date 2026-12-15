"""Finite witness checks for a subset of the supplied OEIS declarations, rows 181–275.

Run with Python 3.10+ and SymPy. All primality inputs are below 2**64.
Each line printed identifies a row in the original CSV and a finite domain.
"""

from functools import lru_cache
from math import comb, gcd, isqrt, prod

import sympy


def prime(n):
    if n >= 2**64:
        raise ValueError(f"Outside the deterministic range: {n}")
    return sympy.isprime(n)


def allp(*ns):
    return all(map(prime, ns))


def test(row, start, end, predicate, excluded=()):
    for n in range(start, end + 1):
        if n not in excluded and not predicate(n):
            raise AssertionError((row, n))
    print(row, f"passed [{start}, {end}]", f"except {excluded}" if excluded else "")


def pairs(row, start, end, predicate, excluded=()):
    test(row, start, end, lambda n: any(
        predicate(n, x, n - x) for x in range(1, n)
    ), excluded)


def triples(row, start, end, predicate, xs=None, excluded=()):
    test(row, start, end, lambda n: any(
        predicate(x, y, n - x - y)
        for x in (xs if xs else range(1, n - 1))
        for y in range(1, n - x)
    ), excluded)


@lru_cache(maxsize=None)
def phi(n):
    return int(sympy.totient(n))


@lru_cache(maxsize=None)
def sigma(n):
    return int(sympy.divisor_sigma(n))


def square(x):
    return isqrt(x)**2 == x


def nonsingular(n, entry):
    # A nonzero determinant mod 1000003 implies a nonzero integer determinant.
    p = 1000003
    a = [[int(entry(i, j)) for j in range(1, n + 1)] for i in range(1, n + 1)]
    for k in range(n):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return False
        a[k], a[pivot] = a[pivot], a[k]
        inv = pow(a[k][k], -1, p)
        for i in range(k + 1, n):
            if a[i][k]:
                c = inv * a[i][k] % p
                for j in range(k + 1, n):
                    a[i][j] = (a[i][j] - c * a[k][j]) % p
    return True


def power_congruence(p):
    if not prime(p) or p % 3 != 2:
        return True
    total = sum(comb(n, k) * comb(n - k, k) * comb(n + k, k)
                for n in range(p) for k in range(n // 2 + 1))
    r = (p + 1) // 3
    b = comb(2 * r, r)
    return ((total * b - 2 * p) // gcd(b, 2 * p)) % (p * p) == 0


def primorial_min(n):
    ps = list(sympy.primerange(2, 200))
    values = [prod(ps[:i + 1]) for i in range(n)]
    return next(m for m in range(2, 5000) if
                all((v + w) % m for i, v in enumerate(values) for w in values[:i]))


def prime_interval(n, sign, upper):
    return any(prime(p) and allp(n*n-n+sign*p, n*n+n-sign*p)
               for p in (range(n+1, 2*n) if upper else range(2, n)))


def main():
    test(181, 2, 150, power_congruence)
    test(182, 1, 30, lambda n: prime(primorial_min(n)))
    test(183, 2, 30, lambda n: primorial_min(n) < n*n)
    seen = {pow(2, n+2, n) for n in range(1, 100001)}
    print(186, "first missing residue at n <= 100000:", next(k for k in range(100001) if k not in seen))
    test(187, 1, 15, lambda n: any(allp(b*2**n-1, b*2**n+1)
                                    for b in range(1, 3**n + 1)))
    test(191, 14, 500, lambda n: sympy.nextprime(n**3-n) <= n**3)
    # This integer bound is below (log_2 n)^2, so the witnesses are sufficient.
    test(192, 4765517, 4765616, lambda n: sympy.nextprime(n*n) <= n*n+(n.bit_length()-1)**2)
    pairs(198, 2, 400, lambda n, x, y: prime(x*x+x*y+y*y), [8])
    pairs(199, 13, 400, lambda n, x, y: 3*x < n and prime(n*x + y*y))
    for row, exponent, end, exceptions in [
        (200, 4, 300, []), (201, 2, 300, []),
        (202, 8, 120, [3, 4, 27, 36, 37, 52]), (203, 16, 7, [2, 4])
    ]:
        test(row, 1, end, lambda n: any(
            prime(x**exponent + (2*n+1-x)**exponent) for x in range(1, n+1)
        ), exceptions)
    for row, start, sign, upper in [(204, 2733, 1, False), (205, 3513, 1, True),
                                    (206, 1829, -1, False), (207, 4518, -1, True)]:
        test(row, start, start + 149, lambda n: prime_interval(n, sign, upper))
    test(208, 8013, 15800, lambda n: (n % 2 == 1 and n <= 15727) or any(
        allp(q, q+6, n-(1+n%2)*q, n-(1+n%2)*q-6)
        for q in range(2, (n-1)//(2+n%2)+1)))
    pairs(210, 1, 300, lambda n, x, y: prime((x*y)**2 + 1), [1, 6, 16, 24])
    pairs(212, 2, 300, lambda n, x, y: prime((x*y)**2+x*y+1))
    pairs(213, 1158, 1400, lambda n, x, y: allp((x*y)**2+x*y-1, (x*y)**2+x*y+1))
    a = 64
    for _ in range(100000):
        a = 3*a//2 if a % 2 == 0 else (3*a + (1 if a%4 == 1 else -1))//4
        if a == 64:
            raise AssertionError("Orbit returns to 64.")
    print(215, "no return to 64 in 100000 steps")
    pairs(216, 2, 400, lambda n, x, y: allp(6*x-1, 12*x-1, 6*y-1, 6*y+1))
    pairs(217, 5, 400, lambda n, x, y: min(x, y)>1 and x!=y and allp(
        6*x-1, 12*x-1, 6*y-1, 6*y+1), [13])
    pairs(218, 2, 400, lambda n, x, y: allp(6*x-1, 12*x-1, 6*y+1, 6*y+5))
    pairs(219, 2, 400, lambda n, x, y: allp(6*x-1, 12*x-1, 6*y-1, 6*y+5))
    pairs(220, 2, 400, lambda n, x, y: prime(x*(x+1)//2+y*y))
    def poly(k, x):
        return (k-2)*x*(x-1)//2+x
    test(221, 3, 99999, lambda k: any(
        all(not prime(poly(k, x)+poly(k+1, n-x)) for x in range(1, n))
        for n in range(3, 300)), [3, 39, 99])
    test(225, 16, 70, lambda n: nonsingular(n, lambda i, j: prime(i+j)))
    test(226, 16, 70, lambda n: nonsingular(n, lambda i, j: i+j == 2 or (
        (i+j)%2 and not prime(i+j))))
    test(227, 121, 145, lambda n: n % 2 == 0 or nonsingular(
        n, lambda i, j: allp(n+i-j, n+j-i)))
    test(228, 22, 70, lambda n: nonsingular(n, lambda i, j: square(i+j)))
    test(229, 177, 200, lambda n: nonsingular(n, lambda i, j: i+j in {i**3 for i in range(1, 8)}))
    print(230, "prime values at n <= 10000:", sum(
        prime(n*n + int(sympy.primepi(n))) for n in range(1, 10001)))
    triples(236, 6, 150, lambda x, y, z:
            allp(2*x-1, 2*y-1, 2*z-1, 2*x*y-1, 2*x*z-1, 2*y*z-1))
    triples(237, 7, 150, lambda x, y, z: allp(
        2*y-1, 2*z-1, 2*x*y-1, 2*x*z-1, 2*y*z-1), [3,4,6,10,15])
    triples(238, 7, 150, lambda x, y, z:
            allp(2*x-1,2*y-1,2*z-1,2*x*y*z-1), [2,3,4])
    triples(239, 3, 150, lambda x, y, z:
            allp(2*x+1,2*y+1,2*z+1,2*x*y*z+1), [1,2,3])
    triples(240, 5, 150, lambda x, y, z: allp(
        2*y+1,2*x*y*z-1,2*x*y*z+1), [3,6])
    triples(241, 6, 150, lambda x, y, z: allp(
        x*y-1,x*z-1,y*z-1), [2,6,10])
    triples(242, 3, 150, lambda x, y, z: allp(
        x*y+1,x*z+1,y*z+1), [1,2,6], [16])
    pairs(243, 6, 300, lambda n, p, q: allp(p, 3*p-10, (p-1)*q-1))
    triples(244, 3, 150, lambda x, y, z: all(
        allp(2*m+1,2*m**3+1) for m in (x,y,z)))
    triples(245, 9, 150, lambda x, y, z: allp(
        2*x+1, 2*y+1, 2*z-1, 2*x**4-1, 2*y**4-1, 2*z**4-1))
    pairs(247, 2, 64, lambda n, x, y: prime(2**x+y))
    pairs(248, 2, 64, lambda n, x, y: prime(2**x+y*(y+1)//2))
    pairs(250, 2, 300, lambda n, x, y: allp(x+n*y, x*x+n*y*y))
    pairs(251, 3, 300, lambda n, x, y: allp(n*x+y, n*y-x))
    test(252, 0, 300, lambda n: (sum(
        allp(n*x+n-x, n*(n-x)-x) for x in range(1, n)
    ) == 1) == (n in (3,4,6,20,24)))
    pairs(253, 2, 300, lambda n, x, y: allp(n*x+y, n*y+x), [30,54])
    pairs(254, 2, 300, lambda n, x, y: prime(n*x*x+y), [8])
    pairs(255, 2, 300, lambda n, x, y: prime(x**4+n*y), [8])
    pairs(256, 6, 300, lambda n, p, q: allp(p, n*q*q+1))
    test(259, 2, 300, lambda n: any(
        prime(sigma(k*k)+phi(n-k*k)) for k in range(1, isqrt(n//2)+1)))
    pairs(260, 2, 300, lambda n, k, m: prime(sigma(k)**2+phi(m)))
    pairs(261, 2, 300, lambda n, k, m: prime(sigma(k)+phi(m)**2))
    pairs(262, 3, 300, lambda n, p, q: prime(p) and prime(((p-1)*phi(q))**4+1))
    pairs(263, 3, 300, lambda n, p, q: prime(p) and prime(((p-1)*phi(q))**2+1), [26])
    pairs(264, 4, 300, lambda n, p, q: prime(p) and prime(((p+1)*phi(q))**2+1), [9,16])
    pairs(265, 4, 300, lambda n, p, q: prime(p) and prime(p*phi(q)-1))
    pairs(266, 3, 300, lambda n, p, q: prime(p) and prime(p*p*phi(q)-1))
    test(267, 4, 300, lambda n: any(
        allp(2*n-1-sigma(k), 2*n-1+sigma(k)) for k in range(1, 2*n)))
    test(268, 1, 300, lambda n: any(prime(2*n+sigma(k)) for k in range(1, 2*n)))
    pairs(269, 1, 300, lambda n, x, y: square(x*phi(y)+1), [1,2,3,6])
    test(270, 0, 300, lambda n: (sum(
        square(k*phi(n-k)+1) for k in range(1, n)
    ) == 1) == (n in (4,5,8,9,12,13,24,33,49)))
    pairs(271, 60, 300, lambda n, k, m: square(k+phi(m)))
    pairs(272, 61, 300, lambda n, k, m: square(sigma(k)+phi(m)))
    pairs(273, 8, 300, lambda n, k, m: square(phi(k)*phi(m)+1), [10,20])
    pairs(274, 8, 300, lambda n, k, m: square(4*(phi(k)+phi(m))+1), [10,19])


if __name__ == "__main__":
    main()
