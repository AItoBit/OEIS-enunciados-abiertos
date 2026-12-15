"""A000224 for bounded numbers of distinct odd prime factors.
Uses exact integer arithmetic. See RepeatedFactors.md for completeness."""
from math import isqrt,prod
from functools import lru_cache
from sympy import primerange
from square_count import pell
import sys
if not __debug__: raise SystemExit("Assertions required")

@lru_cache(None)
def limit(r):
    b=2**r
    for _ in range(2*r):
        b=7*r*b**3
    return b>>r

@lru_cache(None)
def max_K(r):
    small=list(primerange(3,100))[:r]
    return (2**r*prod(p+1 for p in small))**2//prod(small)**2

def count(p,m,e):
    return (p*m+(p+2 if e%2==0 else 2*p+1))//(2*(p+1))

@lru_cache(1024)
def primes(b):
    assert b<2**64
    return list(primerange(3,b+1))

def prime_power(m,a,last):
    y=2*a-1
    for u,v in [(y-1,m-y),(y,m+1-y)]:
        if v<=0 or u%v: continue
        p=u//v
        if p<=last or p%2==0:continue
        w,e=m,0
        while w%p==0:
            w//=p
            e+=1
        if w==1 and count(p,m,e)==a:return True
    return False

def possible(n,a,r):
    m,H=n,a
    prev=2
    for t in range(r,1,-1):
        # q is the least remaining prime, T = 2^t a(m).
        # min(m/T,T/m) >= (q/(q+1))^t > 1 - t/(q+1).
        T=H<<t
        b=t*max(m,T)//abs(m-T)
        if b<=prev: return False
        for p in primes(b):
            if p<=prev: continue
            if p**t>=m:return False
            if m%p==0:break
        else:return False
        e=0
        M=m
        while m%p==0:
            m//=p
            e+=1
        w=count(p,M//m,e)
        if H%w:return False
        H//=w
        prev=p
    return prime_power(m,H,prev)

def run(R):
    countxy=odds=0
    top=limit(R)
    for K in range(5,max_K(R)+1):
        for x,y in pell(K,top):
            countxy+=1
            if x%4!=2 or y%2==0 or x<30:continue
            n,A=x//2,(y+1)//2
            if n>top:continue
            odds+=1
            for r in range(2,R+1):
                if K<=max_K(r) and n<=limit(r) and possible(n,A,r):
                    raise ValueError((n,A,r,K))
    print("Maximum number of distinct prime factors:",R)
    print("Upper bound used for K:",max_K(R))
    print("Upper bound on Y in bits:",top.bit_length())
    print("Positive Pell solutions enumerated:",countxy)
    print("After parity and size filters:",odds)
    print("Remaining candidates: 0")
if __name__=="__main__":
    run(int(sys.argv[1]) if len(sys.argv)>1 else 3)
