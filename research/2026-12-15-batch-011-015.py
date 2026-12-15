from math import isqrt, comb, gcd
from itertools import combinations
from collections import deque, Counter
assert __debug__
# Row 11: factor every polynomial value exactly using a sieve up to sqrt(max).
K=20000
f=lambda k: 3*k*(k+1)+1
P=isqrt(f(K)); sieve=bytearray(b'\x01')*(P+1); sieve[:2]=b'\x00\x00'
for p in range(2,isqrt(P)+1):
    if sieve[p]: sieve[p*p::p]=b'\x00'*(1+(P-p*p)//p)
ps=[p for p in range(2,P+1) if sieve[p]]
counts=Counter()
for k in range(1,K+1):
    x=f(k); factors=[]
    for p in ps:
        if p*p>x: break
        while x%p==0: factors.append(p); x//=p
    if x>1: factors.append(x)
    assert all(p%3==1 for p in factors)
    counts[len(factors)]+=1
print('11:',K,'prime values',counts[1],'exactly two factors',counts[2])
for p in ps[:500]:
    assert sum(f(k)%p==0 for k in range(p))==(2 if p%3==1 else 0)
# Row 12: exact recurrence and modular obstructions.
N=15000
T=[1,1]
for n in range(2,N+1):
    num=(2*n-1)*T[-1]+3*(n-1)*T[-2]
    q,r=divmod(num,n); assert r==0; T.append(q)
assert all(T[n]==sum(comb(n,2*k)*comb(2*k,k) for k in range(n//2+1)) for n in range(100))
def digit2(n):
    while n:
        if n%3==2:return True
        n//=3
    return False
assert all(T[n]%4==1+2*((n//2).bit_count()%2) for n in range(N+1))
assert all((T[n]%3==0)==digit2(n) for n in range(N+1))
assert all((T[n]%(n*n)==1)==bool(sieve[n]) for n in range(4,N+1))
p4=[p for p in ps if 3<p<=N and T[p]%p**4==1]
p3=[p for p in ps if 3<p<=N and T[p]%p**3==1]
print('12:',N,'p^3 hits',p3,'p^4 hits',p4,'even exclusions',sum((n//2).bit_count()%2 for n in range(4,N+1,2)))
# Row 13: enumerate one-point extensions of the named known 28-mark ruler;
# and all one-mark replacements in the named 29-mark ruler at length <=622.
R=[0,3,15,41,66,95,97,106,142,152,220,221,225,242,295,330,338,354,382,388,402,415,486,504,523,546,553,585]
S=[0,7,11,31,43,53,100,121,144,150,202,220,229,268,284,285,356,371,390,416,430,465,467,528,582,590,595,620,623]
def extend(R,L):
    R=sorted(R); D={b-a for a,b in combinations(R,2)}
    assert len(D)==len(R)*(len(R)-1)//2
    hits=[]
    for x in range(R[-1]-L,R[0]+L+1):
        if x in R:continue
        ds={abs(x-r) for r in R}
        if len(ds)==len(R) and not ds&D:hits.append(x)
    return hits
assert len(S)==29 and len({b-a for a,b in combinations(S,2)})==406
print('13: extensions of named 28 at <=622',extend(R,622))
assert not extend(R,622)
assert not any(extend(S[:i]+S[i+1:],622) for i in range(len(S)) if max(S[:i]+S[i+1:])-min(S[:i]+S[i+1:])<=622)
print('13: no improvement by one-mark replacement')
# Row 14: exact cyclic bitset of all nonempty subset residues.
def has_multiple(n,L,omit=-1):
    bits=0;mask=(1<<n)-1;r=1%n
    for i in range(L):
        if i!=omit:
            bits|=((bits<<r)|(bits>>(n-r)))&mask
            bits|=1<<r
            if bits&1:return i+1
        r=10*r%n
    return None
B=9999; longest=0; slow=[]
for n in range(1,B):
    z=has_multiple(n,35)
    if z is None:
        assert any(has_multiple(n,36,omit=i) is not None for i in range(36))
        slow.append(n)
    else:longest=max(longest,z)
assert has_multiple(B,35) is None and has_multiple(B,36)==36
print('14: all n=1..9998; max shortest length <=35',longest,'length-36 proper subset cases',slow)
# Construct the new uniform witnesses on a tested domain.
num=0
for k in range(1,5):
    for n in range(1,min(10**k-1,10000)):
        m=n;t=0
        while gcd(m,10)>1:
            m//=gcd(m,10);t+=1
        for d in range(1,k+1):
            if 9*d+t>9*k or (10**d-1)%m:continue
            v=sum(10**(i+j*d) for i,c in enumerate(str(m)[::-1]) for j in range(int(c)))*10**t
            assert v>0 and v%n==0 and set(str(v))<={'0','1'} and v<(10**(9*k)-1)//9
            num+=1;break
print('14: uniform construction tested',num,'(k,n) pairs')
# Row 15: literal recurrence and late downward-coverage implication.
N=2_000_000; seen={0}; a=[0]
for n in range(1,N+1):
    x=a[-1];a.append(x-n if x>n and x-n not in seen else x+n);seen.add(a[-1])
    assert a[-1]%2==(n*(n+1)//2)%2
seen={0}; forced=0
for n,x in enumerate(a[:-2]):
    seen.add(x)
    if 1<x<=n+1 and x-1 not in seen:
        assert a[n+2]==x-1;forced+=1
seen=set(a)
print('15:',N,'least missing',next(i for i in range(N+1) if i not in seen),'late downward implications',forced)
