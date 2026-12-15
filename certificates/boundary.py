"""Small boundary checks and explicit numerical diagnostics for further rows.

Run with Python 3.11, SymPy 1.14 and mpmath 1.3. All primality tests returning
True must be below 2^64. Larger inputs are used only for compositeness.
The interval estimates and frequency tables are exploratory.
"""
from fractions import Fraction
from math import gcd,isqrt,prod,factorial
from collections import Counter
import sympy as sp
from mpmath import iv,mp
from score import by_eratosthenes
if not __debug__: raise SystemExit('Assertions required')
def prime(v):
    assert v<2**64
    return sp.isprime(v)

# Lucas-Lehmer gives a direct check also for the 127-bit term.
for p in (3,7,127):
    w=4
    for _ in range(p-2):
        w=(w*w-2)%((1<<p)-1)
    assert w==0
print(18,'Lucas-Lehmer for the terms 7, 127 and 2^127-1')
iv.dps=35
for n in range(2,10001):
    assert sp.nextprime(n-1) < iv.mpf(n)**(iv.mpf(n)**(iv.mpf(1)/n))
print(22,'interval comparison at n=2..10000')
unresolved=[]
for n in range(2,201):
    v=n
    while v<2**60 and not prime(v):
        v=int(''.join(str(p)*e for p,e in sorted(sp.factorint(v).items())))
    if v>=2**60: unresolved.append(n)
print(32,'starts 2..200 not certified before 2^60 cutoff',unresolved)

# For fundamental -D use reduced primitive positive definite forms.
# Count both signs of b except at |b|=a, a=c, or b=0.
def h(D):
    count=0
    for a in range(1,isqrt(D//3)+1):
        for b in range(D%2,a+1,2):
            c,r=divmod(b*b+D,4*a)
            if r==0 and a<=c and gcd(a,b,c)==1:
                count+=1 if b==0 or a==b or a==c else 2
    return count
cf={}
for k in range(1,10001):
    if not sp.mobius(k): continue
    D=k if k%4==3 else 4*k
    if D<=10000: cf.setdefault(h(D),[]).append((k,D))
for n in range(1,7):
    table=cf[n]
    K=max(k for k,d in table)
    largest=lambda parity:max([d for k,d in table if d%2==parity],default=0)
    print(36,n,'within |D|<=10000, max radicand and max |D|',K,max(largest(0),largest(1)))
    if n%2==0:print(37,n,'even and odd maxima in that window',largest(0),largest(1))
    print(38,n,'residue of the window maximum modulo 24',K%24)
Q=1
for n in range(16):
    p=int(sp.prime(n+1))
    c=next(c for c in range(4,1000000) if gcd(c,Q)==1 and not prime(c) and prime(Q+c))
    print(39,n,'scaled offset',Fraction(c,p*p))
    assert sum(sp.factorint(c).values())==2
    Q*=p
print(40,'semiprime offsets for n=0..15')

for n in range(3,201):
    v=int(''.join(str(i) for i in range(n*(n-1)//2+1,n*(n+1)//2+1)))
    assert not sp.isprime(v)
print(44,'concatenations composite for n=3..200')
phi=list(sp.sieve.totientrange(1,500001))
for n in range(1,10):
    k=factorial(n)
    if prime(k+1):continue
    p=min(d+1 for d in sp.divisors(k) if d+1>isqrt(k) and prime(d+1) and prime(k//d+1))
    q=k//(p-1)+1
    assert p*q==phi.index(k)+1
    print(46,n,'least inverse totient',p*q)
for n in range(3,10001):
    a=iv.mpf(1) if n==4 else n/(4*iv.tan(iv.pi/n))  # tan(pi/4) is exactly one
    b=n*n/(4*iv.pi)-iv.pi/12
    assert int(a.a)==int(a.b)==int(b.a)==int(b.b)
print(50,'interval check of both floors for n=3..10000')
Q=1
for i in range(30):
    p=int(sp.nextprime(Q+1))
    if p>=2**64:break
    print(53,i+1,p-Q)
    Q*=p-Q

# If q^2 divides Phi_n(n), then q does not divide n and ord_q(n)=n.
# Screen q <= 10^6 and compute the order only when the stronger test passes.
found=[]
for n in range(28342,100001):
    for q in range(n+1,1000001,n):
        if prime(q) and pow(n,n,q*q)==1 and sp.n_order(n,q)==n:
            found.append((n,q))
print(60,'repeated prime divisors q<=10^6 for n=28342..100000',found)
print(69,'first Fermat exponents >16 screened for compositeness')
for e in (32,64,128,256,512,1024,2048):
    assert not sp.isprime(2**e+1)
for n in range(1,12):
    if n==4:continue
    for k in range(1,1000):
        v=prod(range(k+1,k+n+1))+1
        if v>=2**64:break
        if prime(v):
            print(70,n,'witness k',k)
            break
Q=1
h=Fraction(0)
hits=[]
for i in range(1,2001):
    if prime(i):Q*=i
    if sp.mobius(i)==-1:h+=Fraction(1,i)
    if h.denominator==Q:hits.append(i)
print(75,'matches through 2000',len(hits),hits[-5:])
for m in range(2,15):
    B=10**(m+1)
    assert all(not sp.isprime((B**(r+1)-1)//(B-1)) for r in range(1,51))
print(78,'no prime at m=2..14 and repetition count 1..50')
for p in sp.primerange(3,60):
    assert not sp.isprime((10**(p*p)-1)//(10**p-1))
print(79,'tested primes 3..59 give composite quotients')
left=[]
for n in range(1001):
    v=n
    for i in range(50):
        if v==0:break
        if v>=2**32:break
        factors=sp.factorint(v)
        if max(factors,default=0)>10000:break
        v=sum(1<<(int(sp.primepi(p))-1) for p in factors)
    if v:left.append(n)
print(80,'starts 0..1000 left by size and step cutoffs',len(left),left[:10])
u,v=1,1
counts=Counter()
for _ in range(5000):
    counts[str(abs(u))[0]]+=1
    u,v=v,2*v-3*u
print(81,'first digit histogram of 5000 terms',sorted(counts.items()))
primes=by_eratosthenes(4000000)
score=0
scores=[]
for x,y,z in zip(primes,primes[1:],primes[2:]):
    score+=int(z-y>y-x)-int(z-y<y-x)
    scores.append(score)
print(85,'minimum through index',len(primes)-1,min(scores))
print(86,'maximum through index',len(primes)-1,max(scores))
print(87,'positive scores',sum(s>0 for s in scores))
print(88,'negative scores',sum(s<0 for s in scores))
