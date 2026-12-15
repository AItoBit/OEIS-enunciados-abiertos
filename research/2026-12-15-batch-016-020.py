from math import comb, gcd, isqrt
from fractions import Fraction
import numpy as np
import sympy as sp

def sieve(N):
    a=bytearray(b'\x01')*(N+1); a[:2]=b'\x00\x00'
    for p in range(2,isqrt(N)+1):
        if a[p]: a[p*p::p]=b'\x00'*((N-p*p)//p+1)
    return a

N=100000
prime=sieve(N)
missing=set(range(3,N+1,2)); maxq=0
for q in range(1,N):
    s=0
    for d in sp.divisors(q):
        if d>s+1: break
        s+=d
    if s<q: continue
    done={n for n in missing if n>q and prime[n-q]}
    if done: maxq=q; missing-=done
    if not missing: break
assert not missing
print('16',N,'max least practical summand',maxq,flush=True)

count=0
for p in sp.primerange(2,501):
    n=p
    while n<=500:
        c=[comb(n,k)**2*comb(n+k,k) for k in range(n+1)]
        assert all(v%(p*p)==0 for v in c[1:-1])
        if p==2: assert c[-1]%4==2
        else:
            assert c[-1]%(p*p)==2
            r=sum(v*pow(pow(-2,-1,p*p),k,p*p) for k,v in enumerate(c))%(p*p)
            assert r==(1-pow(2,1-n,p*p))%(p*p)
            assert r%p==0 and r!=0
        count+=1; n*=p
print('17 prime powers <=500',count,flush=True)
x=sp.Symbol('x')
for n in range(36,51):
    f=sp.Poly.from_list([comb(n,k)**2*comb(n+k,k) for k in range(n,-1,-1)],x,domain=sp.QQ)
    assert f.is_irreducible
print('17 exact irreducibility n=36..50',flush=True)

p=2**127-1
assert sp.isprime(p)
s=4
for _ in range(125): s=(s*s-2)%p
assert s==0
count=0
for k in range(1,100001):
    q=2*p*k+1
    if q%8 not in (1,7): continue
    count+=1
    assert pow(2,p,q)!=1
print('18 k<=100000 eligible q',count,flush=True)

N=12000
prime=sieve(N)
s=Fraction(0)
for n in range(2,N+1):
    s+=Fraction(1,(n-1)**2)
    if n>3: assert gcd(n,s.numerator)==(n if prime[n] else 1)
print('19 exact rational n<=',N,flush=True)
zero3=[]; zero2=[]; pairs=0
for p in sp.primerange(5,2001):
    h=0; m=p**3
    for t in range(1,p):
        h=(h+pow(t,-2,m))%m; pairs+=1
        if h%(p*p)==0: zero2.append((p,t))
        if h==0: zero3.append((p,t))
assert not zero3 and zero2==[(7,3)]
print('19 p<=2000 t<p pairs',pairs,'mod p^2 zeros',zero2,'mod p^3 zeros',zero3,flush=True)
r=[]
for d in range(7):
    s=sum((Fraction(49,i*i) for i in range(1,22+d)),Fraction())
    r.append(s.numerator*pow(s.denominator,-1,7**4)%7**4)
assert all(r) and r[-1]%7**3!=0
print('19 exceptional pair certificate',r,flush=True)

R=5000; need=R*(R+1)//2
L=300_000_000; base=[p for p,v in enumerate(sieve(isqrt(L))) if v]
row=1; total=0; left=1; squares=[]; mod4=0
for lo in range(2,L+1,2_000_000):
    hi=min(lo+2_000_000,L+1)
    a=np.ones(hi-lo,dtype=np.bool_)
    for p in base:
        if p*p>=hi: break
        start=max(p*p,((lo+p-1)//p)*p)
        a[start-lo::p]=False
    ps=np.flatnonzero(a).astype(np.int64)+lo
    i=0
    while i<len(ps) and row<=R:
        take=min(left,len(ps)-i); total+=int(ps[i:i+take].sum()); i+=take; left-=take
        if not left:
            mod4+=total%4 in (0,1)
            if isqrt(total)**2==total:squares.append((row,total))
            row+=1; left=row; total=0
    if row>R:break
assert row==R+1 and squares==[(38,207936)]
print('20 rows',R,'squares',squares,'mod4 survivors',mod4,flush=True)
