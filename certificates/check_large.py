"""Finite tests of selected declarations from rows 278–371 of indice-completo.csv.

Run with Python 3.10+ and no optimization flag. These checks do not prove universal claims.
One-based P indexes primes. PI counts primes at most its argument.
"""
from array import array
from fractions import Fraction
from itertools import accumulate
from math import gcd,isqrt,prod,comb

if not __debug__:
    raise RuntimeError('Assertions required')
sieve=bytearray(b'\x01')*4_000_001
sieve[0:2]=b'\0\0'
for p in range(2,isqrt(len(sieve)-1)+1):
    if sieve[p]:
        sieve[p*p::p] = b'\x00' * len(range(p*p,len(sieve),p))
P=[0]+[i for i,v in enumerate(sieve) if v]
PI=array('I', accumulate(sieve))

def prime(x):
    if x < 2: return False
    if x < len(sieve): return bool(sieve[x])
    assert x < len(sieve)**2
    for p in P[1:PI[isqrt(x)]+1]:
        if not x%p: return False
    return True

def square(x): return x>=0 and isqrt(x)**2==x
def T(x): return x*(x+1)//2
phi=list(range(100001))
for p in P[1:]:
    if p>=len(phi): break
    for x in range(p,len(phi),p):
        phi[x]-=phi[x]//p

def test(row,lo,hi,f):
    failures=[x for x in range(lo,hi+1) if not f(x)]
    if failures: raise AssertionError((row, failures[:12]))
    print(row,lo,hi,'OK', flush=True)

rem={x%phi[x] for x in range(1,len(phi))}
test(278,0,500,lambda n:n in rem)
def mn(n):return (k+P[n-k] for k in range(1,n))
test(279,10,500,lambda n:any(prime(m) and prime(P[m]-m+1) for m in mn(n)))
test(280,52,500,lambda n:any(prime(m) and prime(P[m]+m+1) for m in mn(n)))
test(281,10,500,lambda n:any(prime(m-1) and prime(P[m]+m) for m in mn(n)))
test(282,22,500,lambda n:any(prime(m-1) and prime(P[m]-m) for m in mn(n)))
test(283,484,1500,lambda n:any(prime(P[m]+m) and prime(P[m]-m) for m in mn(n)))
test(284,4,500,lambda n:any(prime(P[m]+2) for m in mn(n)))
test(285,3,2000,lambda n:any(prime(p) and prime(2*(n-p)+1)
                           for p in (k+phi[n-k] for k in range(1,n))))
test(286,32,2000,lambda n:any(prime(p) and prime(P[p]-p-1) and prime(P[p]-p+1)
                            for p in (phi[k]+phi[n-k]//2+1 for k in range(1,n-2))))
test(287,1076,10000,lambda n:any(prime(p) and prime(p+2) and prime(p+6) and prime(p+8)
                               for p in (3*phi[k]+phi[n-k]-1 for k in range(1,n))))
test(288,3,1000,lambda n:any(prime(2*n-p) and prime(P[p+2]+2) for p in P[1:PI[2*n]+1]))
test(289,31,1000,lambda n:any(prime(2*n+1-2*p) and prime(P[p+2]+2) for p in P[1:PI[n]+1]))
test(290,9,2000,lambda n:any(square(phi[k]*phi[n-k]) for k in range(1,(n+1)//2)))
test(291,21,2000,lambda n:any(square(phi[k]*phi[n-k]+1) for k in range(1,(n+1)//2)))
test(292,2,2000,lambda n:n in {4,7,60,199,267} or any(square(k*phi[n-k]) for k in range(1,n)))
for d,t in enumerate([2,11,4,15,31,4,2,77,4,7],1):
    test(f'294.d={d}',t+1,1000,lambda n:any(prime(P[k]+2*d) and prime(P[P[n-k]]+2*d)
                                          for k in range(1,n)))
test(295,2,150,lambda n:any(prime(P[k]**2-2) and prime(P[n-k]**2-2) and prime(P[P[n-k]]**2-2)
                          for k in range(1,n)))
def a296(n):return sum(prime(PI[k*n]) for k in range(1,n))
test(296,3,1000,lambda n:a296(n)>0)
test(297,0,1000,lambda n:(a296(n)==1)==(n in {5,8,13}))
test(298,1,1000,lambda n:any((k<=3 or (k-3)**2<9*n) and prime(PI[k*n])
                            for k in range(1,isqrt(9*n)+4)))
def a299(n):return sum(prime(isqrt(n-p)) for p in P[1:PI[(n+1)//2]+1])
test(299,6,1500,lambda n:a299(n)>0)
test(300,0,1500,lambda n:(a299(n)==1)==(n in {6,23,24} or 111<=n<=120))
test(301,3,1500,lambda n:any(prime(isqrt(n+p)) for p in P[1:PI[n-1]+1]))
test(302,2,1000,lambda n:any(PI[(j*q+1)*n]%PI[j*n]==0 for j in range(1,n) for q in range(1,(n-1)//j+1)))
def gap(n,k):return PI[(k+1)*n]-PI[k*n]
test(303,2,1000,lambda n:any(gap(n,k)==gap(n,k+1) for k in range(1,n)))
test(304,5,500,lambda n:any(gap(n,k)==gap(n,k+1)==gap(n,k+2) for k in range(1,P[n])))
def a305(n):return sum(prime(n*n-PI[k*n]) for k in range(1,n))
test(305,2,1000,lambda n:a305(n)>0)
test(306,0,1000,lambda n:(a305(n)==1)==(n in {2,3,4,8,10,24,41}))
test(307,7,1000,lambda n:any(prime(n*n+PI[k*n]-1) for k in range(1,n)))
test(308,3,1000,lambda n:any(prime(PI[n*n]-PI[k*n]) for k in range(1,n)))
test(309,2,1000,lambda n:any(prime(PI[n*n]+PI[k*n]-1) for k in range(1,n)))
def pbelow(n):return P[1:PI[n-1]+1]
def a310(n):return sum(prime(P[p]**2+(P[n]-1)**2) for p in pbelow(n))
test(310,1,250,lambda n:(a310(n)>0)==(6%n!=0))
test(311,1,250,lambda n:(a310(n)==1)==(n in {4,5,7,10,11,12,19,21,22,31,42,44}))
test(312,3,250,lambda n:n==9 or any(prime(P[n]**2+(P[p]-1)**2) for p in pbelow(n)))
test(313,4,250,lambda n:any(prime(P[p]+P[n]+1) for p in pbelow(n)))
test(314,10,250,lambda n:n==18 or any(prime(P[p]**2+P[n]**2-1) for p in pbelow(n)))
test(315,1,1000,lambda n:any(square(PI[PI[k*n]]) for k in range(1,n+1)))
test(316,1,1000,lambda n:any(square(8*PI[PI[k*n]]+1) for k in range(1,(n+1)//2+1)))
def primitive(p):
    for k in range(isqrt(p-2)+1):
        a=k*k+1
        if all(pow(a,(p-1)//q,p)!=1 for q in pbelow(p) if (p-1)%q==0):return True
    return False
test(317,2,2500,lambda n:not prime(n) or primitive(n))

def poly(m,x):return ((m-2)*x*x-(m-4)*x)//2
def vals(f,N,lo=0):
    i=lo
    while f(i)<=N:
        yield f(i)
        i+=1
def mask(N,*summands):
    bits=1
    for terms in summands:
        new=0
        for t in terms:new|=bits<<t
        bits=new&((1<<(N+1))-1)
    return bits
def cover(row,N,*terms,start=0):
    x=mask(N,*terms)
    missing=((1<<(N+1))-(1<<start))&~x
    if missing: raise AssertionError((row,(missing&-missing).bit_length()-1))
    print(row,start,N,'OK',flush=True)
def po(m,N,sgn=1):return list(vals(lambda x:poly(m,sgn*x),N))
def general(m,N):return po(m,N)+po(m,N,-1)[1:]
N=40000
cover(318,N,po(3,N),po(4,N),po(5,N))
def franel(n,r):return sum(comb(n,k)**r for k in range(n+1))
def new_prime(n,r):
    m=franel(n,r)
    for k in range(1,n):
        b=franel(k,r)
        while (g:=gcd(m,b))>1:m//=g
    return m>1
test(319,1,60,lambda n:new_prime(n,4))
for r in range(3,10):
    print(320,r,'failure indices through 50:',[i for i in range(1,51) if not new_prime(i,r)])
test(321,4,8,lambda n:any(prime(int('3'*k+str(P[n]))) for k in range(1,3)))
M=100000
tau=[0]*(M+1)
sigma=[0]*(M+1)
f=[0]*(M+1)
for d in range(1,M+1):
    for n in range(d,M+1,d):
        tau[n]+=1
        sigma[n]+=d
        if d<n:f[n]+=d*tau[d]
abdiff={(sigma[i]-i)//gcd(i,sigma[i]) for i in range(1,M+1)}
print(322,'smallest missing through i=100000:',next(x for x in range(M) if x not in abdiff))
test(323,1,M,lambda n:(f[n]==n)==(n==21))
test(324,1,M,lambda n:(n*tau[n]-f[n]==sigma[n])==((n&(n-1))==0))
test(325,1,300,lambda n:any((P[m]+P[n])%(m+n)==0 for m in range(1,10001)))
test(326,1,70,lambda n:any(gcd(m,n)==1 and (comb(2*(m+n),m+n)//(m+n+1))%(m*n)==0 for m in range(1,1201)))
def has_evil(n):
    v=1
    for m in range(1,n+1):
        v=v*(n-m+1)//m
        if v.bit_count()%2==0:return True
    return False
test(327,0,100000,lambda n:(not has_evil(n))==(n in {0,1,2,7,8}))
B=[2,3]
x=1
for n in range(1,3001):
    x*=3
    d=sum(int(c) for c in str(x))
    for p in (2,3):
        while d%p==0:d//=p
    if d>1 and all(d%u for u in B):
        assert prime(d)
        B.append(d)
print(328,329,'sieved through b(3002), first prime absent',next(p for p in P[1:] if p not in B))
def inv(x):return Fraction(1,x)
pr=P[5:13]
for t in range(1,9):
    q=pr[:t]
    lower=sum(inv(u*v) for u,v in zip([1]+q,q))
    tail=prod(1/(1-inv(u*u)) for u in q)-1-sum(inv(u*u) for u in q)
    upper=lower+inv(121*q[-1])+tail
    assert upper < inv(9) if t<8 else inv(9)<lower<upper<inv(8)
    print(330,t,prod(q),lower,upper)
cover(331,N,po(5,N),po(5,N,-1),general(10,N))
for j,k in [(5,7),(5,9),(5,13),(6,5),(6,7),(7,5)]:
    cover(f'332.{j}.{k}',N,po(j,N),po(j,N,-1),general(k,N))
cover(333,N,general(7,N),po(8,N),po(9,N))
def cart(i,S):return {(i,x) for x in S}
S7=(cart(3,[*range(3,20),*range(21,25),26,27,29,30])|
    cart(4,[*range(4,12),13,14,17,19,20,23,26])|{(5,6),(5,9),(6,7),(8,9)})
S5=(cart(3,[*range(3,21),22,24,25,28,29,30,32,37])|
    cart(4,[*range(4,14),15,16,18,*range(20,26),27,28,31,33,34])|
    cart(5,[*range(6,13),20])|cart(6,range(7,11))|{(7,9),(7,11),(8,10),(9,11)})
for m,S in [(7,S7),(5,S5)]:
    A=65
    F=general(m,A)
    pairs={(j,k) for j in range(3,A+2) for k in range(j,A+2) if mask(A,F,po(j,A),po(k,A))==2**(A+1)-1}
    print('m',m,'survivors at boundary',sorted((j,k) for j,k in pairs if k>A))
    assert not any(k>A for j,k in pairs)
    for Bnd in (1024,40000):
        pairs={(j,k) for j,k in pairs if mask(Bnd,general(m,Bnd),po(j,Bnd),po(k,Bnd))==2**(Bnd+1)-1}
        print('m',m,'B',Bnd,'claimed',len(S),'extra',sorted(pairs-S),'missing',sorted(S-pairs))
    assert S<=pairs
for m in range(1,21):
    values=set(vals(lambda x:T(x)//m,20000))
    cover(f'336.m={m}',20000,values,values,values)
def has_ternary_two(x):
    while x:
        x,r=divmod(x,3)
        if r==2:return True
    return False
for k in range(9):
    n=2**k-1
    C=comb(2*n,n)//(n+1)
    assert (C%6==1)==(k in {0,1,5}) and (C%6==5)==(k in {2,8})
# A digit 2 yields a ternary carry in 2*n, so 3 divides C(n) as n+1=2^k.
def carry(k):
    for d in (18,60,k+1):
        if has_ternary_two((pow(2,k,3**d)-1)%(3**d)):return True
    return False
test('337,338,362',9,100000,carry)
a=1
zeros=[]
for n in range(1,1000001):
    if n>2 and a==0:
        assert prime(7*n+6)
        zeros.append(n)
    a=abs(a-gcd(a,7*n+6))
print(339,zeros)
def a340(n):
    return sum(k<n and prime(n-k) and prime(n+k) for k in (p*(1 if n%2 else 2)-1 for p in P[1:PI[n]+1]))
test(340,7,2000,lambda n:a340(n)>0)
test(341,0,2000,lambda n:(a340(n)==1)==(n in {5,7,10,11,12,19,22,30,34,44,46,72,142}))
for offset,base,first,single in [(0,344,2,{5,6,7,10,12,32,38,445,727}),(1,348,1,{4,6,11,21,54,253,325})]:
    V=[PI[T(x)+offset] for x in range(2001)]
    assert all(x<y for x,y in zip(V[1:],V[2:]))
    pos={v:i for i,v in enumerate(V)}
    def a344(n):
        return sum(k<pos.get(V[n]-V[k],0)<n for k in range(first,n))
    test(base,3+first,2000,lambda n:a344(n)>0)
    test(base+1,3+first,2000,lambda n:(a344(n)==1)==(n in single))
    if not offset:
        D={}
        for i in range(2,121):
            s=Fraction()
            for j in range(i,121):
                s=(s+inv(V[j]))%1
                if s in D:
                    assert (*D[s],i,j)==(2,5,4,4)
                D[s]=(i,j)
        print(347,len(D),'distinct fractions')
L=5000
ways=[0]*(L+1)
U=[(i,i*phi[i]) for i in range(1,L+1) if i*phi[i]<=L]
for y,v in U:
    for z,w in U:
        if y<=z and (prime(y) or prime(z)) and v+w<=L:
            for x in range(isqrt(L-v-w)+1):
                ways[x*x+v+w]+=1
test(350,7,L,lambda n:ways[n]>0)
test(351,0,L,lambda n:(ways[n]==1)==(n in {3,5,9,10,17,20,24,25,31,36,45,73,80,101,136,145,388,649}))
# For primes p >= 2 and x, y >= p, each phi(x^2)=x phi(x) >= x.
U2=[(i,i*phi[i]) for i in range(2,2*L+1) if i*phi[i]<=2*L]
represented=set(v+w+u for p,v in U2 if prime(p) for x,w in U2 if p<=x for y,u in U2 if x<=y)
test(352,5,L,lambda n:2*n in represented)
ways=[0]*(L+1)
for x in vals(lambda i:i**3,L):
    for y in vals(lambda i:i**2,L-x):
        for z in vals(T,L-x-y,1):
            ways[x+y+z]+=1
test(353,1,L,lambda n:ways[n]>0)
test(354,1,L,lambda n:(ways[n]==1)==(n in {1,9,21,35,98,152,306}))
N=200000
def powers(c,e):return list(vals(lambda x:c*x**e,N))
for m in [3,4,5,6]:
    cover(f'355.m={m}',N,powers(1,2),powers(1,3),powers(2,3),powers(m,3))
for row,m in [(356,1),(357,3),(358,6)]:
    cover(row,N,powers(1,2),powers(1,3),powers(2,3),powers(m,4))
cover(359,N,powers(2,2),powers(1,3),powers(4,3),powers(1,4))
pairs1=[(1,2),(1,3),(1,4),(1,6),(2,2),(2,3),(2,4),(2,5),(2,6),(2,7),(2,20),(2,21),(2,34),(3,3),(3,4),(3,5),(3,6),(4,10)]
for c,pairs in [(1,pairs1),(2,[(3,4),(3,6),(4,8)])]:
    for j,k in pairs:
        cover(f'{359+c}.({j},{k})',N,vals(T,N,2-c),powers(c,3),powers(j,3),powers(k,3),start=2-c)
def factors(n):
    return {p for p in P[1:PI[n]+1] if n%p==0}
seen={1,2}
last,now=set(),{2}
for j in range(2,1000):
    req=prod(now-last)
    avoid=prod(now&last)
    x=req
    while x in seen or gcd(x,avoid)>1:x+=req
    seen.add(x)
    last,now=now,factors(x)
print(364,'least missing after 1000 terms',next(x for x in range(1,1002) if x not in seen))
squares=powers(1,2)
shifts=set()
for x in vals(lambda i:i*i,isqrt(N)):
    for y in range(isqrt(N-x*x)+1):
        if square(x+24*y):shifts.add(x*x+y*y)
cover(365,N,shifts,squares,squares)
def exp(b):return list(vals(lambda i:b**i,N))
cover(366,N,exp(3),exp(5),squares,squares,start=2)
def semisquares(p):return {x*y for x in exp(4) for y in exp(p*p) if x*y<=N}
cover(367,N,semisquares(3),semisquares(5),squares,squares,start=2)
from collections import Counter
cnt=Counter({0:1})
v=0
for i in range(2,2501):
    v=(sum(c*cnt[v-w] for w,c in cnt.items() if w<=v)-(cnt[v//2] if v%2==0 else 0))//2
    cnt[v]+=1
assert not cnt[5] and not cnt[9]
print(369,'no 5 or 9 through index 2500')
a=[0]
for n in range(100000):
    r=n-a[a[n]]**2
    assert 0<=r<=n
    a.append(a[r]+1)
print(370,'a(100000)',a[-1])

def max_prime_factor(x):
    p=2
    while p*p<=x:
        if x%p==0:
            while x%p==0:x//=p
            if x==1:return p
        p+=1
    return x
def reaches_prime(x):
    for step in range(100):
        p=max_prime_factor(x)
        if p==x:return True
        x=int(str(x//p)+str(p))
    return False
test(371,2,89,reaches_prime)
