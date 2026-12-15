"""Additional bounded checks. Run with Python 3.11 and SymPy 1.14."""
from fractions import Fraction
from math import comb, gcd, isqrt, prod
import sympy as sp

if not __debug__:
    raise SystemExit("Assertions required.")
def prime(n):
    assert 0 <= n < 2**64
    return sp.isprime(n)

b=1
picks=[]
for _ in range(10):
    p=min(sp.factorint(b+1))
    assert prime(p) and b%p
    picks.append(p)
    b*=p
print(5, 'first ten sequence terms', picks)

# After processing divisors up to a point, every number in [0,t] is a
# subset sum. A gap at t+1 cannot be filled by any later, larger divisor.
def practical(n):
    t=0
    for d in sp.divisors(n):
        if d>t+1: return False
        t+=d
    return True

D=10000
sigma=[0]*(D+1)
for d in range(1,D+1):
    for k in range(d,D+1,d):
        sigma[k]+=d
good=[k for k in range(1,D+1) if practical(k)]
G=set(good)
for n in range(3,D,2):
    assert any(q<n and prime(n-q) for q in good)
print(16,'all odd n from 3 to 9999')
for n in range(1,D+1):
    assert n//gcd(n,sigma[n]) not in G or n in G
print(25,'practical denominator implication through 10000')

x=sp.Symbol("x")
for n in range(1,36):
    c=[comb(n,k)**2*comb(n+k,k) for k in range(n+1)]
    assert sp.Poly.from_list(c[::-1],x,domain=sp.QQ).is_irreducible
print(17,'Apéry polynomial irreducible over Q at n=1..35')
for n in range(1,51):
    assert sp.Poly.from_list(list(range(n+1,0,-1)),x,domain=sp.QQ).is_irreducible
print(196,'weighted polynomial irreducible over Q at n=1..50')

for n in range(1,10):
    p=int(sp.nextprime(n-1))
    step=prod(sp.primerange(2,n))
    d=next(d for d in range(step,1000000000,step) if all(prime(p+k*d) for k in range(n)))
    print(21,n,'start',p,'difference',d)

# Use Machin's identity with consecutive alternating-series truncations.
def arctan_interval(q):
    t=sum(Fraction((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(200))
    return t,t+Fraction(1,401*q**401)
a,b=arctan_interval(5)
c,d=arctan_interval(239)
lo,hi=16*a-4*d,16*b-4*c
for n in range(121):
    B=10**n
    k=int(lo*B)
    assert k==int(hi*B) and isqrt(k)**2!=k
    # arctan(1/B) > 1/B - 1/(3B^3). For n=0 the endpoint is exactly 4.
    if n: assert hi*B/(1-Fraction(1,3*B**2)) < k+1
print(23,'no square decimal prefixes at n=0..120 by rational intervals')
print(24,'empty integer intervals at n=0..120 by rational bounds')

P=list(sp.primerange(2,2000))
def mat(n,fn):
    return sp.Matrix([[fn(i,j) for j in range(1,n+1)] for i in range(1,n+1)])
assert [n for n in range(31) if mat(n,lambda i,j:P[i+j-2]).det(method='domain-ge')==0]==[4]
print(26,'only zero determinant at n=4 through n=30')
for n in range(24,41):
    f=mat(n,lambda i,j:int(prime(i+j))).charpoly(x).as_poly()
    assert f.is_irreducible
    assert sp.gcd(f,sp.Poly(f.as_expr().subs(x,-x),x)).degree()==0
print(56,'irreducible prime matrix characteristic polynomial for n=24..40')
print(57,'disjoint spectra at n=24..40, see Results.md for interlacing')
for m in range(3):
    failures=[]
    for n in range(29,51):
        det=mat(n,lambda i,j:int(prime(i**(2**m)+j**(2**m)))).det(method='domain-ge')
        if det==0: failures.append(n)
    if m==1: assert not failures
    print(62,'m =',m,'zero determinants for n=29..50',failures)
print(61,'nonzero determinants for n=29..50')

# Touchard's congruence B(n+p) = B(n+1) + B(n) mod p turns a return
# of the initial p terms into a period. Check no earlier state returns.
for p in (2,3,5,7):
    state=tuple(int(sp.bell(n))%p for n in range(p))
    cur=state
    for d in range(1,(p**p-1)//(p-1)+1):
        cur=cur[1:] + ((cur[0]+cur[1])%p,)
        if cur==state: break
    assert cur==state and d==(p**p-1)//(p-1)
    print(45,'p =',p,'least period',d)

triples=[2**n+2**i+1 for n in range(2,64) for i in range(1,n) if prime(2**n+2**i+1)]
print(76,'three-bit primes below 2^64',len(triples),'largest',max(triples))
hits=[]
for n in range(4,1001):
    if prime(n): continue
    v=n
    for k in range(1,n):
        v=v*10**len(str(n-k))+n-k
        if v>=2**64: break
        if prime(v):
            hits.append((n,v))
            break
print(82,'composite starts through 1000 with a verified prime below 2^64',len(hits),hits[-1])

ps=set(sp.primerange(3,61))
from math import factorial
h=Fraction(0)
seen={}
for n in range(1,1501):
    h+=Fraction(1,n)
    g=gcd(h.numerator,factorial(n))
    if g in ps: seen.setdefault(g,n)
print(89,'first hits for odd primes through 60 at n<=1500',seen)

for n in range(1,500):
    for m in range(1,n):
        assert sp.nextprime(n*m-1) <= n*(m+1)
print(115,'no shorter prime-free interval for n=1..499')
z=1
for n in range(2,10001):
    factor=n//gcd(n,z)
    if prime(n) and not prime(n-2): assert factor==n
    z*=2+factor
print(141,'all eligible primes up to 10000')

u,v=1,3
even=0
close=[]
for i in range(100000):
    even+=int(u%2==0)
    if abs(u-v)==1: close.append(i)
    u,v=v,(u if u%2 else u//2)+(v if v%2 else v//2)
print(137,'even terms among first 100000',even)
print(138,'consecutive differences of magnitude one at i<100000',len(close),'last',close[-1])
print(188,'last square with at most three zero bits through 10^6',max(n for n in range(1,1000001) if bin(n*n)[2:].count('0')<=3))
def nondeficient(x):
    return sp.divisor_sigma(x)>=2*x
deficient=[k for k in range(1,2049) if not nondeficient(k)]
first={}
for n in range(2,1051):
    k=next(k for k in deficient if nondeficient(k*n))
    assert k==3 or k&(k-1)==0
    first.setdefault(k,n)
print(189,'only 3 and powers of two through n=1050')
for m in range(1,11):
    assert first[2**m]==sp.nextprime(2**m)
print(190,'least indices for m=1..10',[first[2**m] for m in range(1,11)])
