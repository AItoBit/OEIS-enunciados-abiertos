"""Finite samples, local obstructions and numerical diagnostics. Python 3.11+."""
from math import gcd,isqrt,prod
from mpmath import iv,mp
from collections import Counter
import sympy as sp

if not __debug__: raise SystemExit('Assertions required')
def prime(v):
    assert v<2**64
    return sp.isprime(v)

def term(i):
    c=(isqrt(8*i+1)-1)//2
    k=i-c*(c+1)//2
    return (c+1)**2-(c-k)**2
last=-1; checked=0
for i in range(50001):
    t=term(i)
    if t<3 or t%2==0: continue
    n=(t-1)//2
    j=i+n+1
    if term(j)!=t+2: continue
    assert any(sum(sp.factorint(term(k)).values())==2 for k in range(i+1,j))
    checked+=1
    last=i
print(98,'valid premise with i<=50000',checked,'last i',last)
# Row 99 requires an infinite set. A finite sample uses the seeds in row 100.
known=set()
for k in (1,393,412,668,932):
    x=k
    while x<=10**7:
        assert x not in known
        known.add(x)
        x+=1+sum(d for d in sp.factorint(x) if d<x)
print(99,'five disjoint prefixes below 10^7, total length',len(known))
a,b=1,0
for n in range(1,1001):
    a,b=a-n*b,b+n*a
    if n in [10,100,1000]:
        assert b!=0
        print(102,n,[(p,int(sp.multiplicity(p,b))*(p-1)) for p in (5,13,17,29)],'numerators over n')

mp.dps=55
for n in [3,5,7,9]:
    # Approximation is only a scale check. It cannot certify irrationality.
    c=(-1)**(n+1)*sp.bernoulli(2*n)*2**(2*n-1)/sp.factorial(2*n)
    ratio=mp.zeta(2*n)/mp.zeta(n)**2
    assert abs(ratio-mp.mpf(int(c.p))/int(c.q)*mp.pi**(2*n)/mp.zeta(n)**2)<mp.mpf('1e-49')
    print(128,n,'approximate ratio',mp.nstr(ratio,20))

X=sp.Symbol("X")
cs=[sp.Poly(sp.cyclotomic_poly(k,X),X) for k in range(1,51)]
for n in range(1,501):
    if not any(v<2**64 and prime(v) for f in cs if (v:=abs(int(f.eval(n))))):
        print(134,'no small witness for n',n)
print(134,'tested n=1..500 using k=1..50, values below 2^64')
unsolved=[]
for n in range(2,501):
    for k in range(1,65):
        v=2*n**k-1
        if v>=2**64:
            unsolved.append(n)
            break
        if prime(v):break
    else:unsolved.append(n)
print(136,'n=2..500 left without a witness under 2^64',len(unsolved),'first ten',unsolved[:10])

z=1
best=(0,0)
for n in range(2,3001):
    z*=n
    s=isqrt(z)
    t=s+(z-s*s>s)
    w=abs(t*t-z)
    if w:
        r=(2*t+w)//(2*w)
        if r>best[0]: best=(r,n)
print(142,'maximum and first index for n=2..3000',best)
b=1;picks=[]
for _ in range(12):
    values=[d+b//d for d in sp.divisors(b) if d*d<=b]
    p=min(min(sp.factorint(v)) for v in values)
    picks.append(p)
    b*=p
print(155,'first twelve terms',picks)

Q=1;hits=[]
for i in range(30):
    if Q*Q+1>=2**64:break
    if prime(Q*Q+1):hits.append(i)
    Q*=int(sp.prime(i+1))
print(169,'prime indices for values below 2^64',hits)

# The rational lower bound on B is obtained by rounding each term down to
# a multiple of 10^-15. Monotonicity permits a single log bound per 25 terms.
iv.dps=30
L=100000
sign=[1]*(L+1)
for p in sp.primerange(2,L+1):
    w=p
    while w<=L:
        for i in range(w,L+1,w):sign[i]*=-1
        w*=p
a=b=0
for n in range(1,L+1):
    t=sign[n]*(-1 if n%2 else 1)
    a+=t
    b+=(10**15*t)//n
    if n<2009: continue
    if n%25==9:
        start=n
        loglog=iv.ln(iv.ln(start))
        lo=iv.sqrt(start)*loglog
        lowb=-loglog/iv.sqrt(start+24)
    if n>5892 and not a<lo:
        assert a<iv.sqrt(n)*iv.ln(iv.ln(n))
    if not b>lowb*10**15:
        assert b> -10**15*iv.ln(iv.ln(n))/iv.sqrt(n)
print(184,'all interval comparisons passed for n=5893..100000')
print(185,'all interval comparisons passed for n=2009..100000')

prev,cur=sp.Poly(1,X),sp.Poly(X,X)
for m in range(1,31):
    assert cur.is_irreducible
    prev,cur=cur,cur*sp.Poly(X+2*m*(m+1),X)-prev*m**4
print(193,'recurrence polynomial irreducible at n=1..30')
for n in range(2,12):
    for j in range(n+1,12*n*n):
        v=sum((k+1)*j**k for k in range(n))
        if v>=2**64:break
        if prime(v):
            print(195,n,'least eligible s =',j)
            break
    if n<=6:
        print(194,n,'prime values among s=1..1000',sum(prime(sum((k+1)*j**k for k in range(n))) for j in range(1,1001)))
for n in range(1,25):
    if n==16:continue
    for p in sp.primerange(2,1000):
        if (n+1)%p and sp.Poly.from_list(list(range(n+1,0,-1)),X,modulus=p).is_irreducible:
            print(197,n,'irreducible modulo',p)
            break
    else:print(197,n,'unresolved through p < 1000')

for d1 in (-6,0,6):
    for d2 in (-6,0,6):
        bad=[]
        for n in range(30,2001):
            found=False
            for q in sp.primerange(2,n//2+1):
                p=n-(1+n%2)*q
                if q>=p:break
                if prime(p) and prime(p-d1) and prime(q+d2):
                    found=True;break
            if not found:bad.append(n)
        print(209,d1,d2,'last exceptions at n=30..2000',bad[-3:])
for exponent in (2,4,8):
    N={2:1000,4:400,8:30}[exponent]
    miss=[n for n in range(3,N+1) if not any(prime((x*(n-x))**exponent+1) for x in range(1,n//2+1))]
    print(211,exponent,N,'last missing',miss[-4:])
for p in [2,3,5]:
    N=400
    miss=[n for n in range(3,N+1) if not any(prime((t**p-1)//(t-1)) for t in (x*(n-x) for x in range(1,n//2+1)))]
    print(214,p,N,'last missing',miss[-4:])
for e in range(4,51):
    s=0;prefix={0}
    for n in range(1,5001):
        p=n**e
        if n>=3: assert s-p not in prefix
        s+=p;prefix.add(s)
print(246,'no witnesses with exponent 4..50 and upper endpoint 3..5000')
u=5
for n in range(1,6):
    assert sp.mobius(u)!=0
    u=(u-1)*u*u+1
print(249,'squarefree terms at n=0..5')
