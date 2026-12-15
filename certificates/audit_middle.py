"""Finite tests for selected rows 91–180. Python 3.11+ and SymPy (tested with 1.14.0).
Large positive primality screens are labelled as candidates. All positive
prime witnesses used in the bounded checks lie below 2**64. No test below
proves an unbounded conjecture by an extrapolation from finite data."""
import fractions as F
import math as m
import sys
import sympy as s
from bisect import bisect_left, bisect_right
from collections import Counter
if not __debug__:
    raise RuntimeError('Run with assertions enabled.')
sys.set_int_max_str_digits(100000)
P = [0] + list(s.primerange(2, 1500000))
Q = set(P[1:])

def prime(n):
    return n in Q if n < 1500000 else s.isprime(n)

# 91. Advance over triangular prime blocks. The primes are indexed from 1.
v = 1
for n in range(2, 301):
    t = n * (n + 1) // 2
    v = m.prod(P[t - n:t]) - v
    if n > 2:
        assert not prime(v), (n, v)
print(91, 'no primes through 300')

# 93. Look for an admissible multiplier divisible by 2·3·5·7.
x = next((x for x in range(210, 210000000, 210) if all((prime(i * x - 1) for i in range(1, 8)))))
print(93, 'k=', x - 1)

# 94. Test the specified quadratic orbit.
v = 1
for n in range(1, 15):
    v = v * v + 2
    if n > 4:
        assert not prime(v), n
print(94, 'no primes through 14')

# 95. Search for odd p with q also prime.
for n in range(4, 20001):
    assert next((p for p in P[2:200] if 2 * n + 1 - 2 * p in Q), 0), n
print(95, 'n ≤ 20000')

# 96. Test for decimal zeros.
for b in range(2, 100001):
    assert '0' in str(b ** 40), b
print(96, 'b ≤ 100000')

# 97. Stop at the first zero when reading from the units digit.
for n in range(16, 50001):
    x = 1 << n
    while x and x % 3:
        x //= 3
    assert x, n
print(97, 'n ≤ 50000')

# 100. A strictly increasing orbit never returns below the cutoff.
U = set()
for k in (1, 393, 412, 668, 932):
    x = k
    while x <= 10 ** 12:
        assert x not in U, (k, x)
        U.add(x)
        x += 1 + sum((d for d in s.factorint(x) if d < x))
print(100, 'no collisions through value 10^12')

# 101. Maintain the sum of the nth through the 2nth prime.
v = sum(P[1:3])
sq = []
for n in range(1, 50001):
    if m.isqrt(v) ** 2 == v:
        sq.append(n)
    v += P[2 * n + 1] + P[2 * n + 2] - P[n]
print(101, 'squares through n=50000', sq)

# 103. Nonacci indices run up to n+1 inclusive.
l = [0] * 8 + [1]
acc = 1
for i in range(9, 1002):
    l.append(sum(l[-9:]))
    acc += l[-1] ** 2
    if i > 9:
        assert not prime(acc), (i - 1, acc)
print(103, 'no primes through 1000')

# 104. Multiplicative orders divide 24. This covers all positive exponents.
for t in range(24):
    assert any(((509203 * pow(2, t, p) - 1) % p == 0 and pow(2, 24, p) == 1 for p in (3, 5, 7, 13, 17, 241)))
print(104, 'verified 24 residue classes')

# 105. Digit sums of Fermat numbers.
vals = [sum(map(int, str((1 << (1 << n)) + 1))) for n in range(12, 18)]
assert not any(map(prime, vals))
print(105, 'digit sums at 12..17', vals)

# 106. Compute reduced fractions exactly.
q = F.Fraction(0)
for n in range(1, 2001):
    q += F.Fraction(1 << n, n)
    if n > 3:
        assert ((q - F.Fraction(2, n)).numerator % (n * n) == 0) == prime(n), n
print(106, 'exact rational check through 2000')

# 107. Append one decimal bit at a time.
a = 0
for k in range(2, P[200] + 1):
    a = 10 * a + int(k in Q)
    if k in Q and k not in (P[2], P[121]):
        assert not prime(a), k
print(107, 'excluded other witnesses through n=200')

# 108. Preserve positivity in the odd-index recurrence.
A = [0, 1]
for n in range(2, 1000001):
    v = A[n // 2]
    A.append(v if n % 2 == 0 else A[-2] - v if A[-2] > v else A[-2] + v)
U = set(A)
print(108, 'first missing among n≤1000000', next((k for k in range(1, len(A) + 1) if k not in U)))

# 109. Conditional primality screen, not a primality certificate.
v = 3
for i in range(2, 15):
    v = v * v + (-1 if i % 2 == 0 else 1) * (v + 1)
    if prime(v):
        print(109, 'probable prime', i)

# 110–112. Reflection of k about n/2 preserves the candidate.
for h in (1, -1):
    zeros = [n for n in range(1, 20001) if not any((prime(k * (n - k) + h) for k in range(1, n // 2 + 1)))]
    print(110 if h == 1 else '111/112', 'zeros through n=20000', zeros)

# 113. Binary masks encode the permitted summands, then their pairwise sums.
masks = 0
for x in range(4, 20001):
    e = s.factorint(x)
    if len(e) == 1 and sum(e.values()) > 1 or sum(e.values()) == 2:
        masks |= 1 << x
sums = 0
for k in range(4, 20001):
    if masks >> k & 1:
        sums |= masks << k
print(113, 'missing through 20000', [k for k in range(1, 20001) if not sums >> k & 1])

# 114. Check the finite base of the 3-adic obstruction.
q = F.Fraction(0)
L = 1
D = []
for n in range(1, 81):
    L = m.lcm(L, n)
    q += F.Fraction(1, n)
    assert L // q.denominator % 81
    if not L // q.denominator % 27:
        D.append(n)
print(114, '27-divisible indices ≤80', D)

# 116. Sample absolute differences between separated prime gaps.
G = {abs(P[2 * n + 2] - P[2 * n + 1] - P[2 * n] + P[2 * n - 1]) for n in range(1, 50001)}
print(116, 'first missing even through n=50000', next((k for k in range(0, 200, 2) if k not in G)))

# 117. Use floor division and the inclusive prime count.
I = [P[n] // (bisect_right(P, n) - 1) for n in range(2, 100002)]
print(117, 'falls for 2≤n≤100000', sum((v > w for v, w in zip(I, I[1:]))))

# 119. A d-digit fixed point must be d^k for 1 ≤ k ≤ 9d. Use exact bisection.
for d in range(2, 1001):
    exps = range(9 * d + 1)
    lo = bisect_left(exps, 10 ** (d - 1), key=lambda k: d ** k)
    hi = bisect_left(exps, 10 ** d, key=lambda k: d ** k)
    for k in range(lo, hi):
        digits = str(d ** k)
        if len(digits) == d and sum(map(int, digits)) == k:
            print(119, d, k)

# 120. Exhibit symmetric prime pairs with an explicit distance cutoff.
for n in range(2, 51):
    assert any((prime((1 << n) - r) and prime((1 << n) + r) for r in range(1, n ** 3 + 1, 2)))
print(120, 'n=2..50 radius n^3')

# 121–122. Test both predicates on the same transform values.
for n in range(2, 61):
    v = sum((i ** (2 * (n - i + 1) ** 2) for i in range(1, n + 1)))
    assert m.isqrt(v) ** 2 != v
    if n > 2:
        assert not prime(v), n
print(121, 122, 'no new primes or squares through 60')

# 124. Evaluate the base-two transform by bit shifts.
for n in range(5, 15):
    v = sum((1 << i * 2 ** (n - i) for i in range(n + 1)))
    assert not prime(v), n
print(124, 'no new primes through 14')

# 125. All candidate prime bases are below the sieve limit.
B = 10 ** 12
powers = set()
for p in P[1:]:
    v = p * p
    while v <= B + 2:
        powers.add(v)
        v *= p
print(125, 'proper prime power pairs through 10^12', [v for v in powers if v + 2 in powers])

# 126. Count prime factors with multiplicity.
print(126, 'semiprimes 2^n+1 through n=55', [n for n in range(1, 56) if sum(s.factorint(2 ** n + 1).values()) == 2])

# 129. Rational irreducibility for primitive integer polynomials.
X = s.Symbol('X')
for n in range(1, 21):
    for typ in range(2):
        poly = s.Poly(sum((m.comb(2 * k, k) ** 2 // (k + 1) ** typ * X ** k for k in range(n + 1))), X)
        assert poly.is_irreducible
print(129, 'both irreducible through 20')

# 130. Direct quadratic-prime count at n = 5.
print(130, 'numerator denominator at n=5', sum((prime(k * k + 3 * k + 1) for k in range(1, 100001))), bisect_right(P, 100000) - 1)

# 131. Incremental geometric sum.
v = 0
for n in range(1, 1501):
    v += 3 ** n + (-2) ** n
    if n > 431:
        assert not prime(v), n
print(131, 'no primes through 1500 after 431')

# 132. Zero determinants are excluded by unique factorization.
p = sum((P[k] * P[k + 3] > P[k + 1] * P[k + 2] for k in range(1, 100001, 4)))
print(132, 'positive and negative through 25000', p, 25000 - p)

# 133. Search for a composite among the first 100 entries of each row.
for n in range(14, 100001):
    assert any((not prime(k * k - k + P[n]) for k in range(1, min(n, 100) + 1)))
print(133, 'verified to 100000')

# 139. Sign is positive for odd binary digit sum.
v = 0
for i, p in enumerate(P[1:100001], 1):
    v += 2 * (p.bit_count() % 2) - 1
    if i > 3:
        assert v >= 0
print(139, 'nonnegative through 100000')

# 140. Restrict the coefficient to odd k below 2^n.
for n in range(2, 18):
    print(140, n, sum((prime(k * 2 ** n + 1) for k in range(1, 2 ** n, 2))))

# 143–146. Memoize explicitly terminating Collatz trajectories.
T = {1: 0}

def delay(v):
    path = []
    while v not in T:
        path.append(v)
        v = 3 * v + 1 if v % 2 else v // 2
    while path:
        x = path.pop()
        T[x] = T[v] + 1
        v = x
    return T[v]
C = Counter((delay(n + 1) - delay(n) for n in range(1, 100001)))
print(143, 144, 145, 146, [C[k] for k in (0, 1, 6, 16, 3, 5, -5)], sorted((k for k in C if abs(k) < 28)))

# 148. Exclude the universal witness x = y = 1.
for k in range(3, 15):
    assert any((prime(x ** k + y ** k + 1) for x in range(1, 11) for y in range(max(2, x), 11)))
print(148, 'examples k=3..14')

# 149–152. Every polygonal summand of order at least 4 bounds its coordinate squared.
N = 5000

def polygonal(m, x):
    return (m - 2) * x * (x - 1) // 2 + x
sets = [[polygonal(k, x) for x in range(m.isqrt(N) + 1) if polygonal(k, x) <= N] for k in range(4, 39)]
C = Counter((x + y + z for x in sets[0] for y in sets[1] for z in sets[2] if x + y + z <= N))
print(149, 'missing through 5000', set(range(5001)) - C.keys())
print(151, 'first missing multiplicity', next((k for k in range(1, 1000) if k not in set(C.values()))))
for k in range(3, 36):
    reps = {x + y + z for x in sets[k - 3] for y in sets[k - 2] for z in sets[k - 1] if x + y + z <= N}
    assert all((any((v - r in reps for r in range(k - 2))) for v in range(N + 1))), k
print(150, 152, '3≤m≤35, 0≤n≤5000')

# 154. Record strict increases in the maximum difference.
t = 2
r = 0
records = []
for n in range(2, 1000001):
    d = m.gcd(n - (2 if n % 2 else 0), t)
    t += d
    if d > r:
        records.append(d)
        r = d
assert all((prime(r) and prime(r - 2) for r in records if r > 5))
print(154, 'records through 1000000', records)

# 156–158. Sorted adjacent prime sums make the first multiple the least index.
S = [0] + [P[i] + P[i + 1] for i in range(1, 100001)]
dic = {v: i for i, v in enumerate(S)}
R = [next((k for k in range(2, 1 + S[-1] // S[n]) if k * S[n] in dic), 0) for n in range(1, 501)]
print(156, 157, 158, 'ratios for n=1..500', max(R), R.count(0), R.count(2))

# 161. Update the previous-index map only after computing the next value.
prev = {}
v = 0
U = {0}
for i in range(10 ** 6):
    w = i - prev.get(v, i)
    prev[v] = i
    v = w
    U.add(v)
print(161, 'first missing through 1000000', next((n for n in range(10 ** 6) if n not in U)))

# 162–164. Evaluate the prime products, gap formula and mode.
G = Counter()
for n in range(1, 100001):
    b = P[n + 2] - P[n]
    c = P[n + 2] - P[n + 1]
    v = P[n] * P[n + 1] % P[n + 2]
    if n > 61:
        assert v == b * c
    G[v] += 1
print(162, 163, 164, 'top three frequencies and primes through 100000', G.most_common(3), sorted((k for k in G if prime(k))))

# 167. Search odd primes between consecutive squares.
for n in range(1, 1001):
    assert any((p in Q and s.jacobi_symbol(n, p) == 1 for p in range(n * n + 1 + n % 2, (n + 1) ** 2, 2)))
print(167, 'through 1000')

# 168. Use two distinct twin-prime centers.
twins = {i for i in range(1, 10001) if 6 * i - 1 in Q and 6 * i + 1 in Q}
sums = {x + y for x in twins for y in twins if x < y}
print(168, 'missing through 10000', set(range(201, 10001)) - sums)

# 171–173. Test both the Jacobi condition and its refinement to every prime divisor.

def pairs(n):
    mod = n if n % 2 else n + 1
    for q in P[1:bisect_right(P, n // 2)]:
        if 2 * q > n:
            break
        p = n - 2 * q if n % 2 else n - q
        if p == 2 or p not in Q:
            continue
        u = q if n % 2 else (q + 1) // 2
        if s.jacobi_symbol(u, mod) == 1:
            yield all((s.jacobi_symbol(u, ell) == 1 for ell in s.factorint(mod)))
for n in range(6, 2001):
    seq = list(pairs(n))
    assert seq, n
    if n % 2 and n > 64 and (n not in (105, 247, 255, 1105)):
        assert any(seq), n
    if n % 2 == 0 and n > 8 and (n not in (32, 152)):
        assert any(seq), n
print(171, 172, 173, 'checked through 2000')

# 174. Rational denominators are invariant under the convention for the sign of B1.
L = []
for n in range(1, 201):
    D = m.lcm(*(int((m.comb(n, k) * s.bernoulli(n - k)).q) for k in range(1, n + 1)))
    if D == m.prod(s.factorint(n + 1)):
        L.append(n)
print(174, 'exact through 200', L)

# 175–178. Search for a prime with one of four sign choices.
for base, maxn in [(2, 60), (3, 39)]:
    for n in range(1, maxn + 1):
        assert any((prime(base ** n + i * base ** k + j) for k in range(n) for i in (1, -1) for j in (1, -1)))
    print('175/176' if base == 2 else '177/178', 'base', base, 'through', maxn)

# 179. Use exact Fermat, Wilson and Lerch quotients.
for n in range(2, 151):
    p = P[n]
    v = abs((sum(((k ** (p - 1) - 1) // p for k in range(1, p))) - (m.factorial(p - 1) + 1) // p) // p)
    if prime(v):
        print(179, 'prime candidate', n, v)
