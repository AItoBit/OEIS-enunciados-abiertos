"""A232616.2 and .3 with x up to 10000 and n up to 32. No cap on y or m.

If v = y^m for y,m > 1, every prime divisor p of m has p < v.bit_length()
and v is a p-th power. A modular filter is necessary by Fermat's theorem.
All surviving candidates are tested by exact integer root extraction.
"""
from sympy import primerange, isprime, integer_nthroot

def filters(limit):
    for p in primerange(2,limit):
        mod=[]; k=0
        while len(mod)<4:
            k+=1
            q=k*p+1
            if isprime(q):
                mod.append((q, {pow(a,p,q) for a in range(q)}))
        yield p,mod

def run(X,N):
    sieve=list(filters((X**N+N).bit_length()))
    solutions=set()
    for x in range(2,X+1):
        for n in range(2,N+1):
            t=x**n
            for sign in (-1,1):
                v=t+sign*n
                for p,mods in sieve:
                    if p>=v.bit_length(): break
                    if v%mods[0][0] not in mods[0][1]: continue
                    if any(v%q not in values for q,values in mods[1:]): continue
                    y,exact=integer_nthroot(v,p)
                    if exact:
                        assert y>1 and y**p==v
                        solutions.add((sign,x,n,int(y),p))
    for sign,x,n,y,p in sorted(solutions):
        print(f'{x}^{n} {sign*n:+d} = {y}^{p}')
    assert solutions=={(-1,2,5,3,3),(-1,2,7,11,2),(1,5,2,3,3),(1,5,3,2,7)}
    # All four bases on the right are prime. Therefore none has another
    # representation with composite exponent and a different base.
    assert all(isprime(y) for _,_,_,y,_ in solutions)
    print(f'Checked {2*(X-1)*(N-1)} signed inputs, x=2..{X}, n=2..{N}, all y,m > 1.')

if __name__=="__main__":
    if not __debug__: raise SystemExit("Assertions required.")
    run(10000,32)
