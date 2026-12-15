"""Exact elimination for A245211. See squarefree_cycles.md for the reduction."""
from functools import lru_cache
from math import gcd, prod
import json
from pathlib import Path

raw, proof = json.loads(Path(__file__).with_name("multipliers.json").read_text())
groups = {int(k): fs for k,fs in raw.items()}

@lru_cache(None)
def certified_prime(p):
    if p == 2:
        return True
    if p < 2:
        return False
    g, fs = proof[str(p)]
    # Lucas' criterion: g has order p-1 modulo every prime divisor of p.
    return (prod(fs) == p-1 and pow(g, p-1, p) == 1
            and all(2 <= q < p and certified_prime(q)
                    and gcd(pow(g, (p-1)//q, p)-1, p) == 1 for q in fs))

@lru_cache(None)
def divisors(x):
    values = {1}
    rest = x
    for p in sorted(factor_pool):
        while rest%p == 0:
            rest //= p
            values |= {d*p for d in values}
    if rest != 1:
        raise ArithmeticError(x)
    return sorted(values)

factor_pool = {p for fs in groups.values() for p in fs}

def composite(x):
    # Each rejection has a proper divisor or a failed Fermat congruence.
    for a in range(2, min(x, 101)):
        if x%a == 0:
            return True
    return any(pow(a, x-1, x) != 1 for a in (2,3,5,7,11,13,17) if a < x)

def check(k):
    M = 2**k+1
    if prod(groups[k]) != M or not all(certified_prime(p) for p in groups[k]):
        raise ArithmeticError(k)
    candidates = []
    count = 0

    # For p > r, residue 0 cannot occur in a cycle of primes p_i modulo r.
    # Overestimate feasible residues by forgetting the starting residue
    # after each step except modulo 3. Empty sets give certified pruning.
    moduli = [r for r in (3,5,11,13,19,7,17,23,29,37) if r < 2**k-1]

    @lru_cache(None)
    def advance(r, residues, d):
        if d == 0:
            return tuple(range(1,r)) if (r-1)//2 in residues else ()
        inv = pow(d,-1,r)
        return tuple(sorted((2*s+1)*inv%r for s in residues if 2*s+1 != r))

    @lru_cache(None)
    def next_options(Q,j,states):
        choices = [M//Q] if j == k else divisors(M//Q)
        options = []
        for q in choices:
            if j < k and Q*q >= (1 << j):
                break
            nxt = []
            for r, residues in zip(moduli,states):
                allowed = advance(r,residues,q%r)
                if not allowed or (r == 3 and j == k and 2 not in allowed):
                    break
                nxt.append(allowed)
            else:
                if j == k or next_options(Q*q,j+1,tuple(nxt)):
                    options.append((q,tuple(nxt)))
        return options

    def visit(qs, Q, last, possible):
        # Q = product of chosen q_i; last is the current additive term.
        nonlocal count
        j = len(qs)+1
        for q, nxt in next_options(Q,j,possible):
            add = 2*last + Q
            if j < k:
                visit(qs+[q], Q*q, add, nxt)
                continue
            count += 1
            if composite(add):
                continue
            values = [add]
            for d in qs:
                r, rem = divmod(2*values[-1]+1, d)
                if rem or r<add or r in values or composite(r):
                    break
                values.append(r)
            else:
                if 2*values[-1]+1 == q*add:
                    candidates.append(values)

    # q_1 = 1, so at k>=3 p_1 must be 2 modulo 3.
    start = tuple((2,) if r==3 else tuple(range(1,r)) for r in moduli)
    visit([], 1, 0, start)
    next_options.cache_clear()
    advance.cache_clear()
    if candidates:
        raise ArithmeticError((k, candidates))
    print(f"k={k:2}  surviving multiplier lists before integer tests: {count:7}  after: 0", flush=True)

if __name__ == "__main__":
    for k in range(3,104,2):
        check(k)
