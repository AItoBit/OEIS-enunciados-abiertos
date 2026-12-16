import sympy as s
from fractions import Fraction
from math import prod
ps=list(s.primerange(3,24))
print('67 bounds', [(j,prod(Fraction(p,p-1) for p in ps[:j])) for j in (2,7,8)])
assert prod(Fraction(p,p-1) for p in ps[:7])<3
assert prod(Fraction(p,p-1) for p in ps[:2])<2
remaining=list(range(1,65536)); witnesses={}
for m in range(1,48):
    nxt=[]
    for n in remaining:
        N=(n<<m)+1
        assert N<2**64
        if s.isprime(N): witnesses[n]=m
        else:nxt.append(n)
    remaining=nxt
print('69 through exponent 47',len(witnesses),'unresolved',len(remaining))
small=list(s.primerange(3,1000)); bases=list(s.primerange(2,100));certs=[]
for m in range(48,301):
    nxt=[]; residues=[pow(2,m,p) for p in small]
    for n in remaining:
        if any((n*r+1)%p==0 for p,r in zip(small,residues)):nxt.append(n);continue
        N=(n<<m)+1
        if not s.isprime(N):nxt.append(n);continue
        odd=n//(n&-n);assert odd%2==1 and odd<(n&-n)*(1<<m)
        a=next((a for a in bases if pow(a,(N-1)//2,N)==N-1),None)
        if a is None:nxt.append(n);continue
        certs.append((n,m,a));witnesses[n]=m
    remaining=nxt
print('69 through exponent 300',len(witnesses),'Proth certificates',len(certs),'unresolved',len(remaining))
print('69 max certified exponent',max(witnesses.values()))
with open('proth.tsv','w') as f:
    for n,m,a in certs: print(n,m,a,sep='\t',file=f)
x=s.Symbol('x'); fact=[]; hit=[]; missing=[]
for n in range(1,31):
    P=prod(x+i for i in range(1,n+1))+1
    if not s.Poly(P,x).is_irreducible:fact.append(n)
for n in range(1,21):
    w=None
    for k in range(1,10001):
        N=prod(range(k+1,k+n+1))+1
        if N>=2**64:break
        if s.isprime(N):w=(n,k,N);break
    if w:hit.append(w)
    elif n!=4:missing.append(n)
print('70 reducible lengths through 30',fact)
print('70 certified finite witnesses',hit)
print('70 no witness in chosen range',missing)
