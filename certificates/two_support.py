"""Fixed points of A245211 with exactly two prime divisors. Python, exact integers."""
from math import isqrt
from collections import Counter

def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))

def weighted_sum(x,e):
    return ((e+1)*x**(e+2)-(e+2)*x**(e+1)+1)//(x-1)**2

def check():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    # Check the closed form independently on small inputs.
    for e in range(1,24):
        for x in range(2,30):
            assert weighted_sum(x,e)==sum((j+1)*x**j for j in range(e+1))
    found=[]
    steps=Counter()
    for a in range(1,24):
        for b in range(1,24):
            T=(a+1)*(b+1)
            steps["exponent pairs"]+=1
            for p in range(a*(b+1)+1,3*T+1):
                if not prime(p):
                    continue
                steps["smaller prime tests"]+=1
                u=weighted_sum(p,a)
                v=(T+1)*p**a
                # F_b(q)/q^b is strictly decreasing. A root is unique.
                def excess(q):
                    return u*weighted_sum(q,b)-v*q**b
                lo=max(p+1,b*(a+1)+1)
                hi=1+2*T*p*p
                if lo>hi or excess(lo)<0 or excess(hi)>0:
                    continue
                steps["binary searches"]+=1
                while lo<hi:
                    mid=(lo+hi)//2
                    if excess(mid)>0:
                        lo=mid+1
                    else:
                        hi=mid
                q=lo
                if excess(q)==0 and prime(q):
                    n=p**a*q**b
                    assert sum(p**i*q**j*(i+1)*(j+1) for i in range(a+1)
                               for j in range(b+1) if i+j<a+b)==n
                    found.append((p,a,q,b,n))
    for k,v in steps.items():
        print(k,v)
    print("All (p,a,q,b,n) with p<q:",found)
    assert found==[(3,1,7,1,21)]

if __name__=="__main__":
    check()
