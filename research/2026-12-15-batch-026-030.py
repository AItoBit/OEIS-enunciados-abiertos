"""Exact modular Hankel certificates and CRT constructions. Requires numpy, sympy."""
from math import gcd, prod
import numpy as np
from sympy import primerange

N=1024
pr=list(primerange(2, 20000))[:2*N-1]
assert len(pr)==2*N-1

def prime_trial(n):
    if n<2:return False
    d=2
    while d*d<=n:
        if n%d==0:return False
        d+=1
    return True
assert all(prime_trial(p) for p in pr)
assert pr==[i for i in range(2,pr[-1]+1) if prime_trial(i)]

def leading_dets(pr,N,m):
    # Symmetric Gaussian elimination with 1x1 and adjacent 2x2 pivots.
    # If both pivots fail, return unknown for the unprocessed suffix.
    assert prime_trial(m)
    H=np.array(pr,dtype=np.int64)[np.add.outer(np.arange(N),np.arange(N))]%m
    out=[None]*(N+1);out[0]=1
    d=1;k=0
    while k<N:
        a=int(H[k,k])
        if a:
            d=d*a%m;out[k+1]=d
            u=H[k+1:,k].copy()
            H[k+1:,k+1:]=(H[k+1:,k+1:]-np.outer(u,u)*pow(a,-1,m))%m
            k+=1
        else:
            out[k+1]=0
            if k+1==N:break
            b=int(H[k,k+1]);c=int(H[k+1,k+1])
            if not b:break
            # inverse of [[0,b],[b,c]] is [[-c/b^2,1/b],[1/b,0]].
            z=pow(b,-1,m)
            u=H[k+2:,k].copy();v=H[k+2:,k+1].copy()
            alpha=(-c*z*z)%m
            update=np.outer(u,u)*alpha+(np.outer(u,v)+np.outer(v,u))*z
            H[k+2:,k+2:]=(H[k+2:,k+2:]-update)%m
            d=d*(-b*b)%m;out[k+2]=d
            k+=2
    return out

# Each product is at most 3*m^3 < 2^63, so int64 arithmetic is exact.
moduli=(65521,1000003)
results=[]
for m in moduli:
    a=leading_dets(pr,N,m)
    assert a[:6]==[v%m for v in (1,2,1,-2,0,288)]
    print('Hankel modulus',m,'zero residues',[i for i,v in enumerate(a) if v==0], 'unknown',sum(v is None for v in a))
    results.append(a)
assert all(any(a[i] not in (0,None) for a in results) for i in range(N+1) if i!=4)
assert all(a[4]==0 for a in results)
# Exact integer null vector for the exceptional index.
v=(6,-3,-2,1)
assert all(sum(pr[i+j]*v[j] for j in range(4))==0 for i in range(4))
print('Hankel: all indices 0..',N,'certified except 4, whose kernel is explicit')

# For 1<=K<=200, construct CRT conditions with all k<K composite,
# and a coprime progression for K*n+1 (Dirichlet proves infinite hits).
def crt_add(r,M,s,p):
    assert gcd(M,p)==1
    return r+M*((s-r)*pow(M,-1,p)%p),M*p

for K in range(1,201):
    r,M=0,1
    small=[p for p in primerange(2,K+1) if (K+1)%p]
    for p in small:r,M=crt_add(r,M,1,p)
    bad=[k for k in range(1,K) if all((k+1)%p for p in small)]
    # A finite search for suitable distinct primes, no asymptotic assumption.
    large=list(primerange(K+1, max(100,10*K*K)))[:len(bad)] if bad else []
    assert len(large)==len(bad)
    for k,p in zip(bad,large):r,M=crt_add(r,M,-pow(k,-1,p)%p,p)
    assert gcd(K*r+1,K*M)==1
    n=r+M*(max(small+large+[K])+1)
    for k in range(1,K):
        assert any((k*n+1)%p==0 and k*n+1>p for p in small+large)
    assert (K*n+1)%(K*M)==(K*r+1)%(K*M)
    if K==200:print('CRT K=200, exceptional k count',len(bad),'modulus bit length',M.bit_length())
print('CRT divisibility and coprimality checked for K=1..200')
