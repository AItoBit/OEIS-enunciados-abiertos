"""Reproduce the finite classification in OEIS A228425 conjecture 5.

Use Python 3.9 or later. No third-party modules are required.
Optional argument: path to FormalConjectures/OEIS/228425.lean for a source check.
"""

import math
from pathlib import Path
import re
import sys


EXPECTED = {
    (3, 4), (3, 6), (3, 28), (3, 46), (3, 52), (3, 82), (3, 88),
    (4, 7), (4, 15), (4, 25), (4, 27), (4, 37), (4, 43), (4, 63), (4, 67), (4, 97),
    (6, 25), (6, 43), (6, 73), (7, 10), (7, 18), (7, 100),
    (10, 15), (10, 19), (10, 27), (10, 37), (10, 55),
    (10, 75), (10, 79), (10, 87), (10, 99),
}


def polygon(k, x):
    return (k - 2) * x * (x - 1) // 2 + x


def prime(v):
    return v >= 2 and all(v % d for d in range(2, math.isqrt(v) + 1))


def first_failure(k, m):
    for n in range(2, 40):
        if not any(prime(polygon(k, x) + polygon(m, n - x)) for x in range(1, n)):
            return n
    return None


def main():
    if len(sys.argv) > 1:
        source = Path(sys.argv[1]).read_text(encoding="utf-8")
        raw = source.split("def sunPolygonalPairs", 1)[1].split("/--", 1)[0]
        pairs = {(int(k), int(m)) for k, m in re.findall(r"\((\d+),\s*(\d+)\)", raw)}
        if pairs != EXPECTED:
            raise ValueError(f"Mismatch in the source list: {sorted(pairs ^ EXPECTED)}")
    tests = {
        (k, m): first_failure(k, m) for k in range(3, 11) for m in range(k + 1, 101)
    }
    survivors = {pair for pair, n in tests.items() if n is None}
    if survivors != EXPECTED:
        raise ValueError(f"Survivor mismatch: {sorted(survivors ^ EXPECTED)}")
    if tests[3, 22] != 39:
        raise ValueError("The cutoff sharpness check failed.")
    print(f"{len(tests)} pairs tested, {len(survivors)} survive and "
          f"{len(tests) - len(survivors)} are excluded.")
    print("The last excluded pair (3, 22) first fails at n = 39.")
    print("The 31 surviving pairs still require proofs for all n greater than 39.")
    if "--csv" in sys.argv[2:]:
        print("k,m,first_failure_through_39")
        for (k, m), failure in sorted(tests.items()):
            print(f"{k},{m},{failure or ''}")


if __name__ == "__main__":
    main()
