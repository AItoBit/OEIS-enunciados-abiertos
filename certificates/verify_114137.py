"""A114137, second question. Independently check the cover from
https://github.com/google-deepmind/formal-conjectures/pull/8071 by samuelburbulla.
A proper composite divisor contradicts semiprimality, even if its factors coincide.
"""
from math import gcd

K = 31578183342437226018483364220022071159573
M = 2**360 - 1
assert K % 2 == 1
for r in range(360):
    d = gcd(2**r + K, M)
    # Any composite sub-divisor below K works.
    for a in range(2, 62000):
        if d % a == 0:
            b = d // a
            if 1 < b and a * b < K:
                break
            for c in range(2, 62000):
                if b % c == 0:
                    b = c
                    break
            if 1 < b and a * b < K:
                break
    else:
        raise ValueError(r)
    assert 1 < a and 1 < b and a*b < K
    assert (2**r + K) % (a*b) == 0 and M % (a*b) == 0
print(f"Verified the double cover for all 360 residues. A114137 omits {K}.")
