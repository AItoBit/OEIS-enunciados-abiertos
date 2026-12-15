"""Check the GCD certificate for TheWaler's A157237 counterexample."""
from math import gcd, prod
from pathlib import Path
import re

proof = (Path(__file__).resolve().parents[1] / "Proofs/Counterexample.lean").read_text()
D = prod(map(int, re.findall(r"\d+", proof.split("let D : ℕ :=")[1].split("have cert")[0])))
n = 333811606269876
N = 2*n - 1
assert n > 59586 and 2**50 >= N and 11*2**46 >= N
count = 0
for x in range(1, 50):
    for y in range(1, 46):
        r = N - 2**x - 11*2**y
        if r > 0 and r % 6 == 1:
            if not 1 < gcd(r, D) < r:
                raise ValueError((x, y, r))
            count += 1
assert count == 549
print(f"A157237({n}) = 0. Found proper divisors for all {count} admissible differences.")
