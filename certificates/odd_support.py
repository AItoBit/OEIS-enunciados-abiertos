"""A245212. Cover all exponent triples on the three possible odd supports.

A zero as upper endpoint denotes infinity, not exponent zero. See WeightedDifference.md.
"""
from fractions import Fraction as Q
from math import prod
from functools import lru_cache
from itertools import product
from collections import Counter

@lru_cache(None)
def coord(p,e):
    if e==0: return Q(0)
    return (1-Q(1,p**(e+1)))/(e+1)

def check(P):
    rhs=2*prod(Q(p-1,p) for p in P)
    @lru_cache(None)
    def val(es):
        xs=[coord(p,e) for p,e in zip(P,es)]
        return prod(1-x/(p-1) for p,x in zip(P,xs))+prod(xs)-rhs
    counts=Counter()
    # Each box is the Cartesian product of inclusive integer intervals.
    stack=[tuple((1,0) for _ in P)]
    cap=0
    while stack:
        box=stack.pop()
        v=[val(t) for t in product(*box)]
        if min(v)>0 or max(v)<0:
            counts['strict']+=1
            continue
        if min(v)>=0 or max(v)<=0:
            finite=[val(t) for t in product(*box) if 0 not in t]
            if min(finite)>0 or max(finite)<0:
                counts['boundary']+=1
                continue
        width=[(coord(p,l)-coord(p,h))/(p-1) for p,(l,h) in zip(P,box)]
        j=min((i for i in range(len(P)) if width[i]),key=lambda i:box[i][0],default=0)
        if not width[j]:
            print("hit",P,box)
            raise AssertionError
        l,h=box[j]
        if sum(bool(t) for t in width)==1:
            def at(e):
                return val(tuple(b[0] if i!=j else e for i,b in enumerate(box)))
            slope=(at(1)-at(0))/coord(P[j],1)
            assert slope!=0
            x=-at(0)/slope
            # A positive rational root uniquely determines the only possible exponent.
            if x>0:
                e=int(1/x)-1
                if l<=e and (not h or e<=h) and e<x.denominator.bit_length():
                    assert x!=coord(P[j],e),(P,box,e)
            counts['linear']+=1
            continue
        mid=(l+h)//2 if h else 2*l-1
        cap=max(cap,mid)
        if cap>10000:
            print("unresolved",P,box)
            raise AssertionError
        for b in [(l,mid),(mid+1,h)]:
            stack.append(box[:j]+(b,)+box[j+1:])
    print(P,counts,'max split',cap,'vertices',val.cache_info().currsize)
if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for p in (7,11,13):
        check((3,5,p))
