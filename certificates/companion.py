"""Finite samples alongside proofs, for reproducibility. Python 3.11 and SymPy."""
from math import comb,log,factorial
from itertools import count
from sympy import primerange,isprime,bernoulli,perfect_power,n_order,primitive_root

if not __debug__:raise SystemExit('Assertions required')
def prime(v):
    assert 0<=v<2**64
    return isprime(v)

ratios=[]
for n in range(3,50001):
    k=next(k for k in count(1) if prime(k*n+1))
    ratios.append((k/(log(n)*log(log(n))),n,k))
print(27,'floating maximum through n=50000',max(ratios))
print(28,'floating maximum from n=10000 to n=50000',max(ratios[9997:]))
for p in primerange(5,501):
    q=2*p-1
    if prime(q):
        assert (bernoulli(2*p)/(2*p*q)).q==12*q
print(41,'exact Bernoulli denominators at eligible primes p<=500')
maxhit=0
for n in range(1,501):
    a=n
    for step in range(1,100001):
        a+=sum(map(int,str(a)))
        if a%n==0:
            maxhit=max(maxhit,step)
            break
    else: raise ValueError(n)
print(92,'positive hits for n=1..500, largest first hitting time',maxhit)

N=100000
tau=[0]*(N+1)
for k in range(1,N+1):
    for j in range(k,N+1,k):tau[j]+=1
pi=good=0
for n in range(1,N+1):
    pi+=prime(n)
    good+=n%tau[n]==0
    assert pi<=2*good
print(118,'pointwise through',N,'prime count',pi,'refactorable count',good)
for n in range(5,9):
    t=sum(factorial(i+1)**factorial(n-i) for i in range(n))
    assert not perfect_power(t)
print(123,'no perfect powers at indices 5..8')
for n in range(5,10000,6):
    assert (pow(2,pow(2,n,3),7)+pow(2,n,7)-1)%7==0
print(135,'multiples of 7 for n = 5 mod 6 up to 9999')

seq=[0,1]
for i in range(1000):seq.append(5*seq[-1]-8*seq[-2])
A=[];B=[]
for k in range(251):
    A.append(sum(comb(k,j)**2*comb(k-j,j)**2*(-16)**j for j in range(k//2+1)))
    B.append(sum(comb(k,j)*comb(k-j,j)*comb(k+j,j) for j in range(k//2+1)))
for p in primerange(2,251):
    if p!=7:
        leg=1 if p%7 in (1,2,4) else -1
        if leg==-1: assert sum((-1)**k*A[k] for k in range(p))%(p*p)==0
        assert (sum((42*k+37)*(-1)**k*A[k] for k in range(p))-p*(21*leg+16))%(p*p)==0
    if p>2:
        assert sum(seq[4*k]*comb(2*k,k)**3*pow(-4096,-k,p*p) for k in range(p))%(p*p)==0
    if p%3==1:
        assert (sum(B[:p])-comb(2*(p-1)//3,(p-1)//3))%(p*p)==0
for row in (159,160,170,180):
    print(row,'checked at every eligible prime p<=250')

def polygon(k,x):return (k-2)*x*(x-1)//2+x
for row,ks in [(222,[3,4,6]),(223,[5])]:
    late=[]
    for k in ks:
        for m in range(k+1,41):
            if row==222 and (m-k)%2==0: continue
            if row==223 and m%6 not in (0,4): continue
            for n in range(2,251):
                if not any(prime(polygon(k,x)+polygon(m,n-x)) for x in range(1,n)):
                    late.append((n,k,m))
    print(row,'through n=250 and m=40, latest failures',sorted(late)[-5:])

for row,delta in [(234,-1),(235,1)]:
    tested=[]
    for p in primerange(11,201):
        g=int(primitive_root(p))
        primitive={i for i in range(1,p) if n_order(i,p)==p-1}
        # Alternate a permutation of the squares and reciprocal multiples
        # of those elements in the nonsquare coset.
        ok=False
        for t in range(1,(p-1)//2):
            h=pow(g,2*t,p)
            if n_order(h,p)!=(p-1)//2: continue
            for i in range(1,p-1,2):
                c=pow(g,i,p)
                if (c+delta)%p not in primitive or (c*h+delta)%p not in primitive:continue
                cycle=[]
                for j in range((p-1)//2):
                    cycle.extend([pow(h,j,p),c*pow(h,-j,p)%p])
                assert sorted(cycle)==list(range(1,p))
                assert all((u*v+delta)%p in primitive for u,v in zip(cycle,cycle[1:]+cycle[:1]))
                tested.append(p);ok=True;break
            if ok:break
        if not ok:
            # F_13 needs a different permutation from the two-coset construction.
            assert p==13
            def walk(path):
                if len(path)==p-1:
                    return path if (path[-1]*path[0]+delta)%p in primitive else None
                for v in range(1,p):
                    if v not in path and (path[-1]*v+delta)%p in primitive:
                        result=walk(path+[v])
                        if result:return result
            cycle=walk([1])
            assert sorted(cycle)==list(range(1,p))
            assert all((u*v+delta)%p in primitive for u,v in zip(cycle,cycle[1:]+cycle[:1]))
            print(row,'explicit F_13 cycle',cycle)
            tested.append(p)
    print(row,'prime fields with explicit cyclic witnesses',tested)
pr=[0]+list(primerange(2,100000))
for d in range(1,11):
    hit=lambda i:prime(pr[i]+2*d)
    missing=[n for n in range(2,1001) if not any(hit(k) and hit(pr[n-k]) for k in range(1,n))]
    print(293,'d',d,'last missing through 1000',max(missing,default=None))
used=set()
seed=1
for block in range(200):
    while seed in used:seed+=1
    v=seed
    while True:
        assert v not in used
        used.add(v)
        if v>seed and str(seed) in str(v):break
        v*=3
print(368,'first 200 blocks, distinct terms',len(used),'last seed',seed)
