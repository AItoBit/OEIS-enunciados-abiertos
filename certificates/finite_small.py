"""Finite evidence for the supplied index, rows 1–90. Python 3.10+.

This uses exact integer and rational operations. Every tested range is finite.
The checks of universal statements do not prove any untested case.
"""
from bisect import bisect_right
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt

if not __debug__:
    raise SystemExit("Run without -O so assertions are enabled.")

L = 2_010_000
prime = bytearray(b'\x01')*(L+1)
prime[:2] = b'\x00\x00'
for p in range(2, isqrt(L) + 1):
    if prime[p]:
        prime[p*p::p] = b'\x00' * (1+(L-p*p)//p)
primes = [p for p in range(L+1) if prime[p]]


def pi(n):
    assert 0 <= n <= L
    return bisect_right(primes, n)


def factors(n):
    assert 0 < n <= L**2
    answer = Counter()
    for p in primes:
        if p*p > n:
            break
        while n % p == 0:
            answer[p] += 1
            n //= p
    if n > 1:
        answer[n] += 1
    return answer


def check(rows, info):
    print(rows, info)


def square(n):
    return isqrt(n)**2 == n


w = bytearray([1, 2, 2])
i = 2
while len(w) < 1_000_000:
    w.extend([1+i%2]*w[i])
    i += 1
check(1, f"ones among first 10^6 terms = {w[:1000000].count(1)}")

assert all(primes[n]**n < primes[n-1]**(n+1) for n in range(1, 301))
check(2, "stronger power comparison for 1 ≤ n ≤ 300")

parts = [1] + [0]*200
for k in range(1, len(parts)):
    for i in range(k, len(parts)):
        parts[i] += parts[i-k]
for x in parts[2:]:
    for k in range(2, x.bit_length()+1):
        lo, hi = 2, x
        while lo <= hi:
            m = (lo+hi)//2
            assert m**k != x
            if m**k < x:
                lo = m+1
            else:
                hi = m-1
check(3, "no nontrivial perfect powers among partition numbers through 200")

for n in range(2, 1501):
    a = len({k*k % n for k in range(n)})
    assert bool(n != 2 and prime[n]) == ((n*n-1) % (a*(a-1)) == 0)
check(4, "square residue criterion for 2 ≤ n ≤ 1500")

hits = [k for k in range(2, 100001) if pow(2, k, k**4-1) == 1]
assert hits == [16, 256, 65536]
check(6, f"solutions for 2 ≤ k ≤ 100000 = {hits}")

N = 50000
sigma = [0]*(N+1)
tau = [0]*(N+1)
phi = list(range(N+1))
usigma = [0]*(N+1)
for d in range(1, N+1):
    for j in range(d, N+1, d):
        sigma[j] += d
        tau[j] += 1
        if prime[d]:
            phi[j] -= phi[j]//d
        if gcd(d, j//d) == 1:
            usigma[j] += d

for k in range(2, 7):
    sums = [0]*1001
    for d in range(1, len(sums)):
        for j in range(d, len(sums), d):
            sums[j] += d**k
    assert len({Fraction(sums[n], n**k) % 1 for n in range(1, 1001)}) == 1000
check(7, "distinct fractional parts for 2 ≤ k ≤ 6 and 1 ≤ n ≤ 1000")
assert all(n*tau[n] % sigma[n] for n in range(3, N+1, 2))
check(8, "no odd harmonic number for 3 ≤ n ≤ 50000")
assert all(pow(2, p-1, p**3) != 1 for p in primes[1:] if p < 100001)
check("9–10", "no failure of the p³ order-lifting criterion for odd primes ≤ 100000")
check(11, f"prime cube differences for k=1..800 = {sum(prime[3*k*(k+1)+1] for k in range(1,801))}")

x, y = 1, 1
for n in range(2, 1501):
    u = (2*n-1)*y + 3*(n-1)*x
    assert u % n == 0
    x, y = y, u//n
    if n >= 4:
        assert bool(prime[n]) == (y % (n*n) == 1)
check(12, "central trinomial criterion for 4 ≤ n ≤ 1500")

marks = [0,7,11,31,43,53,100,121,144,150,202,220,229,268,284,285,
         356,371,390,416,430,465,467,528,582,590,595,620,623]
assert len(marks) == 29 and len({b-a for a,b in combinations(marks,2)}) == 406
check(13, "length 623 feasible, all 406 positive differences distinct")


def least_binary_decimal(n):
    queue = deque([(1 % n, 1)])
    seen = {1 % n}
    while queue:
        r, m = queue.popleft()
        if not r:
            return m
        for digit in (0, 1):
            t = (10*r + digit) % n
            if t not in seen:
                queue.append((t, 10*m + digit))
                seen.add(t)
    raise AssertionError(n)


for k in range(1, 4):
    b = 10**k-1
    limit = least_binary_decimal(b)
    assert limit == (10**(9*k)-1)//9
    assert all(least_binary_decimal(n) < limit for n in range(1, b))
check(14, "positive n below each endpoint for k=1,2,3")

seen, x = {0}, 0
for i in range(1, 100001):
    x = x-i if x > i and x-i not in seen else x+i
    seen.add(x)
check(15, f"least missing Recamán value after 100000 steps = {next(k for k in range(100001) if k not in seen)}")

h = Fraction(0)
for n in range(2, 1001):
    h += Fraction(1, (n-1)**2)
    if n > 3:
        assert gcd(n, h.numerator) == (n if prime[n] else 1)
check(19, "reciprocal-square numerator gcd for 4 ≤ n ≤ 1000")
hits = [(n,sum(primes[n*(n-1)//2:n*(n+1)//2])) for n in range(1,501)]
assert [(n,x) for n,x in hits if square(x)] == [(38,207936)]
check(20, "among rows 1..500 only row 38 sums to a square, 456²")

for n in range(2, 1400):
    k = next(k for k in range(1, n) if prime[n*k+1])
    assert n*k+1 < n*n and (k-1)**4 < n**3
check("29–31", "both bounds for 2 ≤ n ≤ 1399")
for k, nmax in [(3,125), (4,36), (5,17), (6,10), (7,6), (8,5)]:
    for n in range(2,nmax+1):
        a,b = n**k, (n+1)**k
        assert pi(b)*a < pi(a)*b
check(33, "indices n=2..125,36,17,10,6,5 at k=3,4,5,6,7,8 respectively")
assert len({Fraction(pi(n*n), n*n) for n in range(1,1401)}) == 1400
check(34, "distinct prime-count densities at squares for n=1..1400 only")
seen = set()
for i in range(2,101):
    h = Fraction(0)
    for j in range(i,101):
        h += Fraction(1,pi(j*j))
        assert h % 1 not in seen
        seen.add(h % 1)
check(35, f"all {len(seen)} interval sums through endpoint 100 have distinct fractional parts")

for n in range(5, N+1):
    if not prime[n]:
        assert (n-max(factors(n).values())) % phi[n]
check(42, "no composite witness for 5 ≤ n ≤ 50000")
for n in range(1,1401):
    assert primes[pi(n*n)]-n*n <= phi[n]+1
check(43, "least-prime totient bound through n=1400")

for n in range(2, N-11):
    if not prime[n] and phi[n+12] == phi[n]+12 and sigma[n+12] == sigma[n]+12:
        p = isqrt(n+16)-4
        assert n == p*(p+8) and all(prime[p+i] for i in (0,2,6,8))
check(47, "prime quadruple criterion through n=49988")
hits = [n for n in range(1,N+1) if sigma[n] == 2*usigma[n]]
assert 108 in hits and all(n%216 == 108 for n in hits)
check("48–49", f"through 50000, all {len(hits)} terms ≡108 mod 216 and only 108 primitive")
assert all(str(n) != ''.join(str(p)+str(e) for p,e in factors(n).items()) for n in range(2, N+1))
check(51, "no fixed point for 2 ≤ n ≤ 50000")
assert [k for k in range(1,224) if phi[k*k+1] == k*phi[k+1] and not prime[k+1]] == [8]
check(52, "only exception through 223 is 8")

counts = [sum(prime[n*n+s*s] for s in range(1,n)) for n in range(1001)]
assert all(counts[n] > 0 and 5*counts[n] >= pi(n) for n in range(2,1001))
assert (counts[2],counts[10],counts[12]) == (1,4,1)
check("54–55", "positive counts and lower bound through 1000, despite analytic failure of the global lower bound")
for n in range(1,8):
    assert pi(n**n + n*n) > pi(n**n - 1)
for n in range(1,21):
    assert pi(2**n + primes[n-1]) > pi(2**n - 1)
check("58–59", "prime interval witnesses through 7 and 20 respectively")
s = 0
t = 1
for k in range(1, 10001):
    t *= 3
    s += 1 if (t >> k) & 1 else -1
check("63–65", f"a(10000)={s}, finite sample only")

f = 1
for n in range(1, 1001):
    f *= n
    assert str(f).count('6') != 24
check(66, "no factorial indexed 0..1000 contains exactly 24 sixes")
assert all(sigma[n] % n != 5 for n in range(1,N+1))
check(67, "no positive x ≤ 50000 with σ(x) mod x = 5")

x = 103
for _ in range(1001):
    y, rev = x, 0
    while y:
        rev = 3*rev + y%3
        y //= 3
    assert x != rev
    x += rev
check(68, "no ternary palindrome at indices 0..1000")

for p in (3,5,13,17,19,31):
    vals = [comb(2*k,k)**3 for k in range(p*p+1)]
    assert sum(vals) % (p**3) == 8+p*p
    assert sum(vals[:p*(p-1)+1]) % (p**3) == p*p
check("71–72", "both congruences for p=3,5,13,17,19,31")
for n in (1,3,5,13,15,39,65,195):
    assert sum(comb(2*k,k)**3 for k in range((n+1)//2)) % (n*n) == 0
check(73, "all subsets of {3,5,13}")
powers = Counter()
for p in primes:
    v = p*p
    if v >= primes[-1]:
        break
    while v < primes[-1]:
        powers[pi(v)] += 1
        v *= p
assert max(powers.values()) <= 2
check(74, f"at most two prime powers for consecutive prime pairs up to {primes[-1]}")

for k in range(5,11):
    assert all(str(x**k) != str(x**k)[::-1] for x in range(2,10001))
check(77, "no palindromic powers for bases 2..10000 and exponents 5..10")

for n in range(123,1400):
    assert any(prime[p] and prime[p+2] for p in range(n*n+1,(n+1)**2-2))
check(83, "strictly interior twin-prime pair for every n=123..1399")

a,b = 1,1
last = {}
for i in range(2, 1000001):
    a,b = b,(a+b)%i
    last[b] = i
check(90, f"last indices for 0..9 through 10^6 = {[last[k] for k in range(10)]}")
