"""Exact checks for rows 21--25, frozen index 2026-12-12.
Requires sympy solely to propose factorizations; primality is checked recursively.
"""
from functools import lru_cache
from math import gcd, isqrt, prod
from fractions import Fraction
from sympy import factorint

@lru_cache(None)
def prove_prime(n):
    if n == 2: return True
    if n < 2 or n % 2 == 0: return False
    fac = {int(p): int(e) for p,e in factorint(n-1).items()}
    assert prod(p**e for p,e in fac.items()) == n-1
    assert all(prove_prime(p) for p in fac)
    # Full factorization of n-1 and Lucas/Pocklington witnesses.
    for p in fac:
        assert any(pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//p,n)-1,n)==1
                   for a in range(2,min(n,1000)))
    return True

def sieve(N):
    s=bytearray(b'\x01')*(N+1); s[:2]=b'\0\0'
    for p in range(2,isqrt(N)+1):
        if s[p]: s[p*p::p]=b'\0'*((N-p*p)//p+1)
    return s

# 21: published candidates A061558; first one adapted to d>0.
ds=[1,1,2,6,6,30,150,1210230,32671170,224494620,1536160080,1482708889200,
    9918821194590,266029822978920,266029822978920,11358256064006271420,
    341976204789992332560,128642760444772214170530,2166703103992332274919550]
s=sieve(100)
for n,d in enumerate(ds,1):
    p=next(i for i in range(n,100) if s[i])
    assert d>0 and all(prove_prime(p+k*d) for k in range(n))
print('21: certified all 190 progression terms for lengths 1..19; recursive primes:',prove_prime.cache_info().currsize,flush=True)

# 22: ln 2 > 69/100 from 2*(1/3+1/(3^3*3))=56/81.
# ln(n/2^j) >= 2*(n-2^j)/(n+2^j), so (a/b)^2 < log(n)^2.
N=10_000_000; s=sieve(N); last=2; count=0
for q in range(3,N+1):
    if not s[q]: continue
    n=last+1; j=n.bit_length()-1; t=1<<j
    a=69*j*(n+t)+200*(n-t); b=100*(n+t)
    assert (q-n)*b*b<a*a
    last=q; count+=1
print('22: consecutive prime gaps:',count,'; all n=2..',last,flush=True)

# 23/24: certified integer fixed-point intervals for Machin's identity.
# Each positive term lies between floor(S/den) and ceil(S/den).
# Stop when next term <= 1/S; alternating remainder bounded by it.
def atan_inv(q,S):
    lo=hi=0; j=0; power=q
    while True:
        den=(2*j+1)*power
        v,r=divmod(S,den); w=v+bool(r)
        if v==0:
            if j%2: lo-=w
            else: hi+=w
            return lo,hi
        if j%2: lo-=w; hi-=v
        else: lo+=v; hi+=w
        j+=1; power*=q*q
M=2000; S=10**(2*M+30)
a,b=atan_inv(5,S); c,d=atan_inv(239,S)
lo,hi=16*a-4*d,16*b-4*c
assert 3*S<lo<hi<4*S
assert 100*hi<315*S
m=1; rejected_mod100=0
res={i*i%100 for i in range(100)}
for n in range(M+1):
    v=lo*m//S
    assert v==hi*m//S
    assert isqrt(v)**2!=v
    rejected_mod100+=v%100 not in res
    if n:
        assert hi*m*(3*m*m)<(v+1)*S*(3*m*m-1)
    m*=10
print('23: certified nonsquare pi prefixes n=0..',M,'; mod100 excludes',rejected_mod100,flush=True)
print('24: certified collision interval empty n=1..',M,'; n=0 by atan(1)=pi/4',flush=True)

# 25: independent divisor-sum sieve and practicality via sorted factor blocks.
N=200_000
sigma=[0]*(N+1); spf=list(range(N+1))
for d in range(1,N+1):
    for i in range(d,N+1,d):sigma[i]+=d
    if d>=2 and spf[d]==d:
        for i in range(d*d,N+1,d):
            if spf[i]==i:spf[i]=d
practical=bytearray(N+1);practical[1]=1
for n in range(2,N+1):
    p=spf[n]; q=n; m=1
    # Remove prime factors in increasing order and use Stewart-Sierpinski.
    while q>1:
        p=spf[q]
        if p>sigma[m]+1:break
        while q%p==0:q//=p;m*=p
    practical[n]=(q==1)
checked=0
for n in range(1,N+1):
    d=n//gcd(n,sigma[n]); checked+=practical[d]
    assert not practical[d] or practical[n]
# verify product threshold for residual primes >=5 with <=6 distinct factors
assert Fraction(5,4)*Fraction(7,6)*Fraction(11,10)*Fraction(13,12)*Fraction(17,16)*Fraction(19,18)<2
print('25: n=1..',N,'; practical denominators:',checked,flush=True)
