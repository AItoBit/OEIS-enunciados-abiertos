"""Check the algebra in PolygonalObstruction.md and exhibit three instances.

Python 3 with SymPy. The finite computations illustrate the proof. Only the
symbolic identity is used for all parameters, with the unlimited progression
of primes supplied by Dirichlet's theorem in the written argument.
"""
from math import gcd, isqrt

import sympy as sp
from sympy.ntheory.modular import crt


def polygonal(k, a):
    return (k - 2) * a * (a - 1) / 2 + a


m, x, y, z = sp.symbols("m x y z", integer=True)
D = m**2 - 1
c = (m**2 - 2*m - 1) / 2
C = c**2 + D * ((m-2)**2 + 2) / 8
T = D * (x+z) / 2 - c
U, V = (m-1)*x - (m+1)*z + 1, 2*m*y - (m-2)
S = polygonal(m+1, x) + polygonal(m+2, y) + polygonal(m+3, z)
assert sp.expand(m*D*S + C - T**2 - D*(V**2 + 2*U**2)/8) == 0

d, t = 1, 1
for _ in range(3):
    assert d*d - 2*t*t == -1
    M = 32*t*t + 1
    B = t*t * (16*t*t+1)
    assert 64*B == M*M - 1
    assert B == t*t * (3**2 + 2*(2*d)**2)
    const = int(C.subs(m, M))
    assert const % 64 == 25
    assert (const - 1) % B == 0 and (const + M//2 + 1) % M == 0
    q0, step = map(int, crt([32, B, M], [27, -1, -4*t]))
    assert gcd(q0, step) == 1
    q = q0
    while q <= isqrt(const) or not sp.isprime(q):
        q += step
    assert q < 2**64
    n, rem = divmod(q*q - const, M*(M*M-1))
    assert n > 0 and rem == 0 and q % 16 == 11
    print(f"d = {d}, t = {t}, m = {M}, prime = {q}, n = {n}")
    d, t = 3*d + 4*t, 2*d + 3*t
