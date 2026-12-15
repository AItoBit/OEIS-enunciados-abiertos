"""Cross-check rows 4 and 224 with independent short calculations."""
from pathlib import Path
from math import isqrt
from csv import DictReader
from sympy import isprime
from square_count import pell
from polygonal_pairs import EXPECTED, polygon, prime

if not __debug__:
    raise SystemExit("Assertions required")
root=Path(__file__).resolve().parents[1]
for K in range(5,1024):
    got=sorted(pell(K,10000))
    brute=[(x,y) for y in range(1,10001) if (x:=isqrt(z:=K*y*y+4-K))**2==z]
    assert got==sorted(brute),K
print("4 All Pell enumerations for K=5..1023, Y=1..10000 match direct search")
for n in range(3,1501,2):
    a=len({x*x%n for x in range(n)})
    assert ((n*n-1)%(a*(a-1))==0)==prime(n)
print("4 Checked all odd inputs from 3 to 1499 against the original definition")
rows=list(DictReader((root/'verification/survivors.csv').open()))
assert len(rows)==31 and {(int(r['k']),int(r['m'])) for r in rows}==EXPECTED
for r in rows:
    k,m,B,count,x,n,p=map(int,r.values())
    assert B==10**6 and count==B-1 and 1<=x<n<=B
    assert p==polygon(k,x)+polygon(m,n-x) and prime(p)
    assert not any(isprime(polygon(k,i)+polygon(m,n-i)) for i in range(1,x))
print("224 Accepted all 31 extremal witnesses by trial division and checked every earlier split")
