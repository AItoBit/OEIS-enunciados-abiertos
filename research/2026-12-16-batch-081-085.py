import sys, math
from collections import Counter
from sympy import isprime
sys.set_int_max_str_digits(0)
a,b=1,1
counts=Counter()
for n in range(12000):
    assert a != 0 and a%3 != 0
    counts[int(str(abs(a))[0])]+=1
    a,b=b,2*b-3*a
print('A087455 12000 exact leading digits:',sorted(counts.items()))
# Search ONLY even composite starts and a two-block prime, with matching widths.
for d in range(2,6):
    B=10**d
    candidates=0; prime=0; last=None
    for n in range(B//10+2,B,2):
        x=(B+1)*n-1
        assert x==int(str(n)+str(n-1))
        candidates+=1
        if isprime(x):
            prime+=1; last=(n,x)
    print('A087571 width, even starts, prime witnesses, last:',d,candidates,prime,last)
# For any finite fixed set of primes, n a multiple of their product avoids all of them.
Q=2*3*5*7*11*13*17*19
for d in range(len(str(Q))+1,14):
    B=10**d; n=(B//10//Q+1)*Q
    assert B//10<n<B and math.gcd((B+1)*n-1,Q)==1
print('finite prime cover controls passed')
