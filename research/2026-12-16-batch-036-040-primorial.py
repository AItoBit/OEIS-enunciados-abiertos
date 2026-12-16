from math import gcd,isqrt,prod
from functools import lru_cache
from fractions import Fraction
from sympy import factorint, primerange, isprime
P=list(primerange(2,50000))
@lru_cache(None)
def prove_prime(n):
    if n<10000:return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    if not isprime(n):return False # discovery only, never used to certify a rejection
    F=1
    for p,e in sorted(factorint(n-1,limit=10000).items(),reverse=True):
        p,e=int(p),int(e)
        if not prove_prime(p):continue
        assert (n-1)%p**e==0
        if not any(pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//p,n)-1,n)==1 for a in range(2,100)):continue
        F*=p**e
        if F*F>n:
            assert (n-1)%F==0
            return True
    return False

def composite_witness(n):
    if any(n%p==0 and n!=p for p in P[:50]):return True
    return any(pow(a,n-1,n)!=1 for a in range(2,20) if a<n)
Q=1; ratios=[]; certified=[]
for n in range(41):
    if n:Q*=P[n-1]
    q=P[n]
    for c in range(q*q,q**3):
        if gcd(c,Q)!=1:continue
        if not any(c%p==0 for p in P[n:__import__("bisect").bisect_right(P,isqrt(c))]):continue
        N=Q+c
        if composite_witness(N):continue
        if not prove_prime(N):
            print('unresolved',n,c,flush=True);break
        assert any(c%p==0 and prove_prime(c//p) for p in P[n:__import__("bisect").bisect_right(P,isqrt(c))])
        r=Fraction(c,q*q);ratios.append((r,n));certified.append(n)
        print(n,c,r,flush=True);break
    else:print('no candidate',n,flush=True)
print('certified',certified,'max',max(ratios),flush=True)
