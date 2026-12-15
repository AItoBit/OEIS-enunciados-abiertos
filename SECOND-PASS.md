# Second pass on the OEIS snapshot

15 December 2026 · [All 371 statements](PROGRESS.md) · [Verification of full statements](replay/README.md)

[Row 275](replay/README.md#scope-of-the-replay) now has a complete Lean replay of the refutation at $n=4722$. This brings the replay count to 27, including 18 proofs and 9 refutations. The counterexample was already known.

The second pass focuses on nine more statements where a structural argument can improve on the initial computation. The complete results in the replay table are counted separately. No partial statement below is counted as a complete Lean solution to the original conjecture.

## Results and remaining steps

| Rows | What is established | What remains |
|---|---|---|
| 4 · [A000224](certificates/RepeatedFactors.md) | No odd composite with at most four distinct primes works, even allowing repeated factors. When squarefree, five primes are also excluded. The quotient cannot be a square. | At least five prime factors, with a repeated factor if there are exactly five. |
| 48–49 · [A063880](certificates/A063880.md) | At most three primes with multiplicity at least two force the core to be 108. An odd primitive solution needs at least five distinct prime divisors. | Four or more repeated primes in an even alternative and five or more in an odd one. |
| 137–138 · [A120424](certificates/HalfFibonacci.md) | Infinitely many unit gaps are equivalent to infinitely many terms that are powers of two. There are at most $O(\sqrt N)$ such gaps through index $N$. Infinitely many would force upper even density above 0.54807. | Decide whether powers of two recur infinitely often and whether the even density has the proposed limit. |
| 144–145 · [A153330](certificates/CollatzBoth.md) | A bound in [Nikzad, Frinkle and Bagherzadeh, p. 48](https://hexagonmath.org/pdf/2611.00033v1#page=48) implies both the exceptional index sets and the representation by 5 and 8. The [single-orbit argument](certificates/CollatzSingle.md) gets the four index sets directly from Theorem 2.23. Both arguments apply to terminating pairs. | Certify the external analytic estimate and its large finite height record in Lean. |
| 221 · [A228425](certificates/PolygonalSieve.md) | Only 3, 39 and 99 survive through order one billion. Testing totals through 32 suffices for this exclusion and 31 does not. The sum of reciprocals of the possible orders converges. | Exclude all larger orders and prove sufficiency for every total for each of the three survivors. |
| 323 · [A245211](certificates/squarefree_cycles.md) | The only squarefree fixed point with at most 104 prime factors, or with an even number of prime factors, is 21. For [arbitrary multiplicities](certificates/FixedSupport.md), 21 is the only fixed point with at most two primes. Every fixed number of distinct primes admits an effective finite search. | Non-squarefree numbers with three or more distinct primes, and squarefree cases with odd prime count above 104. |

## Computation and scope

| Problem | Reproducible calculation | Output |
|---|---|---|
| A000224 | [C++ and GMP](certificates/prime_support.cpp) · [Python reference](certificates/repeated.py) | [9,869,974 Pell solutions](verification/prime-support.txt) · [Three factors in Python](verification/support-python.txt) |
| A063880 | [Exact rational intervals](certificates/verify_63880.py) | [Cases](certificates/verify_63880.txt) |
| A120424 | [Block identities](certificates/check_half_fibonacci.py) | [Test log](certificates/half_fibonacci.log) |
| A153330 | [Integer and rational checks](certificates/check_collatz_gaps.py) | [Finite record and exceptional pairs](certificates/collatz_gaps.log) |
| A228425 | [Order sieve](certificates/consecutive_sieve.cpp) · [Sharp cutoff](certificates/cutoff.py) | [Rejections](certificates/consecutive_sieve.txt) · [Trial division](certificates/cutoff.txt) |
| A245211 | [Two-prime cross-check](certificates/two_support.py) | [529 exponent pairs](certificates/two_support.txt) |
| A245211 | [Cycle verifier](certificates/squarefree_cycles.py) · [Primality certificates](certificates/multipliers.json) | [Odd counts up to 103](certificates/squarefree_cycles.txt) |

From the repository root, run the following with assertions enabled and GMP and SymPy installed.

```sh
cd certificates
g++ -std=c++17 -O3 -fsanitize=undefined prime_support.cpp -lgmpxx -lgmp -o /tmp/oeis-support
/tmp/oeis-support 4
python3 repeated.py 3
python3 verify_63880.py
python3 check_half_fibonacci.py
python3 check_collatz_gaps.py
g++ -std=c++17 -O3 consecutive_sieve.cpp -o /tmp/oeis-sieve
/tmp/oeis-sieve 1000000000
python3 cutoff.py
python3 two_support.py
python3 squarefree_cycles.py
```

All nine results above retain their original hypotheses. Arithmetic verifiers, written arguments and Lean proofs have different scopes. An external estimate used in the Collatz argument is an explicit mathematical dependency. The calculations cover the finite pieces listed in the [note](certificates/CollatzBoth.md). No priority claim is made.
