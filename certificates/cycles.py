"""Finite witness certificates for A229232 conjectures 1 to 3, Python 3.10+.

For (1) a successful cycle on n distinct labels, n >= 3, supplies 2n different
permutations by rotation and reversal. The count divided by 2n is thus positive.
For (2) and (3) we check the closing edge even for n = 1 or 2.
"""
from functools import lru_cache
from math import isqrt
from random import Random

@lru_cache(None)
def prime(p):
    return p >= 2 and all(p%d != 0 for d in range(2, isqrt(p)+1))

def find(n, a, b):
    rng = Random(n + 1009*a + 3*b)
    adj = [set()] + [{v for v in range(1,n+1) if prime(a*u*v+b)}
                     for u in range(1,n+1)]
    for attempt in range(150):
        free = set(range(1,n+1))
        start = min(free, key=lambda x: (len(adj[x]), rng.random()))
        free.remove(start)
        path = [start]
        budget = 1000
        def extend():
            nonlocal budget
            if not free:
                return start in adj[path[-1]]
            if budget <= 0 or not (adj[start] & free):
                return False
            budget -= 1
            def rank(v):
                return (len(adj[v] & free) + (start in adj[v]), rng.random())
            for v in sorted(adj[path[-1]] & free, key=rank):
                if budget <= 0:
                    break
                path.append(v)
                free.remove(v)
                if extend():
                    return True
                path.pop()
                free.add(v)
            return False
        if extend():
            assert sorted(path) == list(range(1,n+1))
            for u,v in zip(path,path[1:] + path[:1]):
                assert prime(a*u*v+b)
            return path
    raise RuntimeError(f"No witness found at {(n,a,b)}")

def exception(n, a, b):
    # Exhaustive subset recursion. Fixing vertex 1 loses no cycles.
    @lru_cache(None)
    def possible(u, remaining):
        if not remaining:
            return prime(a*u+b)
        return any(prime(a*u*v+b) and possible(v,remaining - {v}) for v in remaining)
    return not possible(1,frozenset(range(2,n+1)))

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required.")
    assert exception(13,1,-1) and exception(4,2,1)
    for row,lo,exclude,a,b in [(231,6,13,1,-1),(232,2,0,2,-1),(233,1,4,2,1)]:
        for n in range(lo,121):
            if n != exclude:
                print(row,n,*find(n,a,b))
