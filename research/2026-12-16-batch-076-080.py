"""Exact bounded checks; run with Python 3 and SymPy, assertions enabled."""
import sympy as s
from collections import Counter

# 76: baseline primality in the deterministic <2^64 range.
P=list(s.primerange(2,1000)); cnt=Counter(); survivors=0; prime_pairs=[]
for n in range(2,64):
 for i in range(1,n):
  x=(1<<n)+(1<<i)+1
  if n%2==i%2==0: assert x%3==0
  if n==2*i:
   j=i
   while j%3==0: j//=3
   if j>1: assert not s.isprime(x)
  if all(x==p or x%p for p in P): survivors+=1
  if s.isprime(x): prime_pairs.append((n,i));cnt[n]+=1
print('76',len(prime_pairs),survivors,len(cnt),[n for n in range(2,64) if n not in cnt])
assert len(prime_pairs)==164
# Proth certificates beyond the baseline; no probabilistic primality decisions.
cert=[]; trials=0
for n in range(64,257):
 for i in range(n//2+1,n):
  x=(1<<n)+(1<<i)+1; trials+=1
  k=(1<<(n-i))+1
  assert k%2==1 and k<(1<<i) and x==k*(1<<i)+1
  if any(x%p==0 for p in P): continue
  for a in [2,3,5,7,11,13,17,19,23,29,31]:
   if pow(a,(x-1)//2,x)==x-1:
    cert.append((n,i,a));break
print('76 Proth',trials,len(cert),len(set(n for n,i,a in cert)),max(cert))
assert len(cert)==307
with open('proth-076.tsv','w') as f:
 for n,i,a in cert: f.write(f'{n}\t{i}\t{a}\n')
# 77: full finite region on roots, exponent range.
count=0
for x in range(2,100001):
 for k in range(5,21):
  z=str(x**k); assert z!=z[::-1];count+=1
print('77',count)
# 78/79: exact divisor search for Phi_{p^j}(10), for p^(j-1)<=200.
primes=list(s.primerange(2,2000001)); cases={}
for p in s.primerange(2,201):
 d=p
 while d<=200:
  if d>2:
   n=d*p
   q=3 if p==3 else next((q for q in primes if q%n==1 and pow(10,n,q)==1 and pow(10,d,q)!=1),None)
   if q:
    assert sum(pow(10,d*i,q) for i in range(p))%q==0
    assert q<10**(d*(p-1))
   cases[d]=(p,q)
  d*=p
print('78 cases', sorted(cases.items()))
# Additional explicit factors located independently / cross-checked from the published tables.
for p,q in [(7,505885997),(23,1383520823947)]:
 assert sum(pow(10,p*i,q) for i in range(p))%q==0
 assert 1<q<10**(p*(p-1))
# 80: exact finite graph; arbitrary prime powers handled mathematically.
B=1000000
spf=list(range(B+1)); idx={}; j=0
for p in range(2,B+1):
 if spf[p]==p:
  idx[p]=j;j+=1
  if p*p<=B:
   for k in range(p*p,B+1,p):
    if spf[k]==k: spf[k]=p
cut=B.bit_length(); memo={0:True,1:True}; stats=Counter(); first_escape=None
for n in range(2,B+1):
 x=n; support=[]
 while x>1:
  p=spf[x];support.append(idx[p])
  while x%p==0:x//=p
 if len(support)==1: memo[n]=True
 elif max(support)>=cut: memo[n]=None
 else:
  a=sum(1<<i for i in support);memo[n]=a if a<=B else None
for n in range(2,B+1):
 path=[]; seen=set(); x=n
 while type(memo[x]) is int:
  if x in seen: raise AssertionError(('cycle',path,x))
  seen.add(x);path.append(x);x=memo[x]
 v=memo[x]
 for y in path:memo[y]=v
 stats['converges' if v else 'escapes']+=1
 if v is None and first_escape is None:first_escape=n
print('80',stats,first_escape)
assert stats['converges']==97364 and stats['escapes']==902635
def a(n):
 return sum(1<<(int(s.primepi(p))-1) for p in s.factorint(n)) if n>1 else 0
for d in range(1,7):
 for m in ((1<<d)+1,2*((1<<d)+1)):
  seq=[m]
  while m and m<=B and len(seq)<30:
   m=a(m);seq.append(m)
  assert m==0
  print(d,seq)
