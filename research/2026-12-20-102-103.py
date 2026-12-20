from math import gcd
from fractions import Fraction

def period(p, expected):
    st = [0]*8 + [1]
    initial = st[:]
    total = zeros = 0
    for k in range(expected):
        total = (total + st[0]**2) % p
        zeros += total == 0
        st = st[1:] + [sum(st) % p]
    assert st == initial and total == 0
    return zeros

periods = [(2,10),(3,91),(5,488281)]
counts = [(p,L,period(p,L)) for p,L in periods]
assert counts == [(2,10,9),(3,91,31),(5,488281,97700)]
assert all(gcd(L,M)==1 for i,(_,L) in enumerate(periods) for _,M in periods[i+1:])
density = Fraction(1)
for p,L,Z in counts:
    density *= Fraction(L-Z,L)
print('periods and zero counts:', counts)
print('CRT upper density bound:', density, float(density))

def vp(a,p):
    if a==0: return None
    a=abs(a); v=0
    while a%p==0: a//=p;v+=1
    return v
for p,E in [(5,5),(13,3),(17,3),(29,2),(37,2),(41,2)]:
    a,b=1,0
    targets={p**e-1:e for e in range(1,E+1)}
    val={}
    for n in range(1,p**E+2):
        a,b=a-n*b,b+n*a
        if n in targets or n-2 in targets: val[n]=vp(b,p)
    for n,e in targets.items():
        q=(p**e-1)//(p-1)
        vals=[val[n],val[n+2]]
        assert min(v for v in vals if v is not None)==q,(p,e,vals,q)
        assert all(v is None or v>=q for v in vals)
        print('p,e,baseline,valuations:', p,e,q,*vals)
