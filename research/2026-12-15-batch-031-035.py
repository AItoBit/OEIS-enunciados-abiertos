from math import gcd,isqrt,lcm
from bisect import bisect_right
from fractions import Fraction
import numpy as np

# Exact prime counts at all queried powers <= 400,000,000.
N=20000
X=N*N
powers={}
for k in range(3, X.bit_length()):
    n=2; a=[]
    while n**k<=X:
        a.append(n**k); n+=1
    if len(a)>1: powers[k]=a
queries=sorted(set([n*n for n in range(1,N+1)]+[v for a in powers.values() for v in a]))
small=np.ones(isqrt(X)+1,dtype=bool); small[:2]=False
for p in range(2,isqrt(isqrt(X))+1):
    if small[p]: small[p*p::p]=False
primes=np.flatnonzero(small).tolist()
counts={}; offset=0; qi=0; block=2_000_000
for lo in range(0,X+1,block):
    hi=min(lo+block,X+1)
    arr=np.ones(hi-lo,dtype=bool)
    if lo==0: arr[:2]=False
    for p in primes:
        if p*p>=hi: break
        start=max(p*p,((lo+p-1)//p)*p)-lo
        arr[start::p]=False
    qj=bisect_right(queries,hi-1,qi)
    if qj>qi:
        c=arr.cumsum(dtype=np.int32)
        for q in queries[qi:qj]: counts[q]=offset+int(c[q-lo])
    offset+=int(arr.sum()); qi=qj
assert qi==len(queries) and counts[10000]==1229
print('pi',X,counts[X],flush=True)
# Row 33
checks=0; failures=[]
for k,a in powers.items():
    for i,(x,y) in enumerate(zip(a,a[1:]),2):
        checks+=1
        if counts[x]*y<=counts[y]*x: failures.append((k,i,x,y))
print('row33',checks,'k range',min(powers),max(powers),'failures',failures,flush=True)
# Row 34
seen={}; collisions=[]; increases=[]
for n in range(1,N+1):
    q=Fraction(counts[n*n],n*n)
    if q in seen: collisions.append((seen[q],n,str(q)))
    seen[q]=n
    if n>1 and counts[(n-1)**2]*n*n<=counts[n*n]*(n-1)**2: increases.append(n-1)
print('row34',N,'collisions',collisions,'last nondecrease',max(increases),'count',len(increases),'after threshold',[n for n in increases if n>15646],flush=True)
# Row 35: common denominator residue EXACT, no hash-only certificate.
M=500
A=[counts[n*n] for n in range(2,M+1)]
D=lcm(*A)
prefix=[0]
for a in A: prefix.append((prefix[-1]+D//a)%D)
res={}; conflict=None
for i in range(len(A)):
    for j in range(i+1,len(A)+1):
        r=(prefix[j]-prefix[i])%D
        if r in res:
            conflict=(res[r],(i+2,j+1)); break
        res[r]=(i+2,j+1)
    if conflict: break
print('row35',M,'intervals',len(res),'denominator bits',D.bit_length(),'collision',conflict,flush=True)
# Row32: exact trial division, limited to 3 splices, stop on a prime or gcd(n,10)=1.
def factors(n):
    a=[]; p=2
    while p*p<=n:
        while n%p==0: a.append(p); n//=p
        p=3 if p==2 else p+2
    if n>1: a.append(n)
    return a
max_steps=0; witness=[]
for n in range(2,10001):
    x=n; steps=0
    while gcd(x,10)!=1:
        f=factors(x)
        if len(f)==1: break
        x=int(''.join(map(str,f))); steps+=1
        assert steps<=3
    if steps>max_steps: max_steps=steps; witness=[n]
    elif steps==max_steps: witness.append(n)
print('row32',9999,'max steps',max_steps,'first witnesses',witness[:10],flush=True)
# Row31: exact trial division of every candidate until a prime is found.
# Only need a witness; here compute least, continuing beyond prior 1e6.
P=primes
assert P[-1]>=19997
records=(0,0); calls=0
for n in range(1000001,1020001):
    for k in range(1,n):
        x=n*k+1; calls+=1
        assert isqrt(x)<=P[-1], (n,k,x)
        if all(x%p for p in P[:bisect_right(P,isqrt(x))]):
            assert x<n*n
            if k>records[0]: records=(k,n)
            break
    else: raise AssertionError(n)
print('row31',20000,'calls',calls,'record k,n',records,flush=True)
