"""Finite integer verification of the squarefree subcase in A000224.
See SquareCounts.md for the two reductions and the exact search bounds."""
from math import isqrt
from functools import lru_cache
from sympy import primerange
import sys
if not __debug__: raise SystemExit("Assertions required")

@lru_cache(None)
def bound(r):
    U=1
    for t in range(r,0,-1):
        U*=2*t*(U<<t)**2
    return U

def pell(K,limit):
    """All positive solutions of X^2-K Y^2=4-K with Y <= limit."""
    w=isqrt(K)
    N=4-K
    if w*w==K:
        for y in range(1,min(-N,limit)+1):
            x=isqrt(K*y*y+N)
            if x*x-K*y*y==N:yield x,y
        return
    m,d,a=0,1,w
    prev,u=1,a
    prevq,v=0,1
    while v<=limit:
        m=d*a-m
        d=(K-m*m)//d
        a=(w+m)//d
        p,q=a*u+prev,a*v+prevq
        assert abs(u*q-p*v)==1
        A=u*u-K*v*v
        B=u*p-K*v*q
        C=p*p-K*q*q
        assert B*B-A*C==K and A!=0
        for b in range(-w-1,w+2):
            D=K*b*b+A*N
            if D<0:continue
            s=isqrt(D)
            if s*s!=D:continue
            for z in ({s,-s} if s else (0,)):
                if (z-b*B)%A:continue
                h=(z-b*B)//A
                x,y=h*u+b*p,h*v+b*q
                if x>0 and v<=y<q and y<=limit:
                    assert x*x-K*y*y==N
                    yield x,y
        prev,u=u,p
        prevq,v=v,q

# Dividing the products by an initial prime leaves (m,H) where
# m=product of remaining primes, H=product of their successors.
def possible(m,H,t,last):
    if H<=m or m<=(last+1)**t:return False
    if t==2:
        S=H-m-1
        D=S*S-4*m
        if S<0 or D<0:return False
        d=isqrt(D)
        return d*d==D and (S-d)%2==0 and S-d>2*last and d>0
    # m/H >= (p/(p+1))^t > 1-t/(p+1)
    upper=t*H//(H-m)
    if upper<=last: return False
    # No primality test beyond 64 bits is needed in this scan.
    assert upper<2**64
    for p in primerange(last+1,upper+1):
        if p**t>=m:break
        if m%p==0 and H%(p+1)==0 and possible(m//p,H//(p+1),t-1,p):
            return True
    return False

def run(R):
    top=bound(R)
    count=odd=0
    for K in range(5,4**R):
        for x,y in pell(K,top):
            count+=1
            if x%4!=2 or y%2==0:continue
            n,A=x//2,(y+1)//2
            if n>top or n<15:continue
            odd+=1
            for r in range(2,R+1):
                if K>=4**r or n>bound(r):continue
                if possible(n,A<<r,r,2):raise ValueError((K,n,A,r))
    print("Maximum number of prime factors:",R)
    print("Upper bound used for Y:",top)
    print("Positive Pell solutions enumerated:",count)
    print("After parity and size filters:",odd)
    print("Surviving squarefree candidates: 0")

if __name__=="__main__":
    run(int(sys.argv[1]) if len(sys.argv)>1 else 4)
