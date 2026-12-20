# Second pass on the OEIS snapshot

15 December 2026 · [All 371 statements](PROGRESS.md) · [Verification of full statements](replay/README.md)

[Row 275](replay/README.md#scope-of-the-replay) now has a complete Lean replay of the refutation at $n=4722$. [Row 276](replay/Row276.md) also passed the full Lean check at $n=7588$. This brings the replay count to 28, including 18 proofs and 10 refutations. Both counterexamples were already known.

The second pass focuses on ten more statements where a structural argument can improve on the initial computation. The complete results in the replay table are counted separately. No partial statement below is counted as a complete Lean solution to the original conjecture.

## Results and remaining steps

| Rows | What is established | What remains |
|---|---|---|
| 4 · [A000224](certificates/RepeatedFactors.md) | No odd composite with at most four distinct primes works, even allowing repeated factors. When squarefree, five primes are also excluded. The quotient cannot be a square. | At least five prime factors, with a repeated factor if there are exactly five. |
| 48–49 · [A063880](certificates/A063880.md) | The [core is 108 through $10^{30}$](certificates/CoreBound.md) and for any size with at most three repeated primes. An odd primitive solution needs at least six prime bases. An alternative with four prime bases must be divisible by 4096. | Larger cores with at least four repeated primes if even, or six if odd. |
| 137–138 · [A120424](certificates/HalfFibonacci.md) | Infinitely many unit gaps are equivalent to infinitely many terms that are powers of two. There are at most $O(\sqrt N)$ such gaps through index $N$. Infinitely many would force upper even density above 0.54807. | Decide whether powers of two recur infinitely often and whether the even density has the proposed limit. |
| 144–145 · [A153330](certificates/CollatzBoth.md) | A bound in [Nikzad, Frinkle and Bagherzadeh, p. 48](https://hexagonmath.org/pdf/2611.00033v1#page=48) implies both the exceptional index sets and the representation by 5 and 8. The [single-orbit argument](certificates/CollatzSingle.md) gets the four index sets directly from Theorem 2.23. Both arguments apply to terminating pairs. | Certify the external analytic estimate and its large finite height record in Lean. |
| 221 · [A228425](certificates/PolygonalSieve.md) | Only 3, 39 and 99 survive through order one billion. Testing totals through 32 suffices for this exclusion and 31 does not. The sum of reciprocals of the possible orders converges. | Exclude all larger orders and prove sufficiency for every total for each of the three survivors. |
| 323 · [A245211](certificates/squarefree_cycles.md) | The only squarefree fixed point with at most 104 prime factors, or with an even number of prime factors, is 21. For [arbitrary multiplicities](certificates/FixedSupport.md), 21 is the only fixed point with at most two primes. Every fixed number of distinct primes admits an effective finite search. | Non-squarefree numbers with three or more distinct primes, and squarefree cases with odd prime count above 104. |
| 324 · [A245212](certificates/WeightedDifference.md) | The equality holds for powers of two. Every other number with at most two distinct prime factors is excluded. All odd numbers greater than one with at most three primes are excluded. | Even numbers with two or more distinct odd prime factors and odd numbers with at least four distinct primes. |

## What Lean checked

[Build and axiom checks](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/49493724222) · [All local proof modules](Proofs/)

The [compiler record](verification/lean.txt) includes the SHA-256 digest of each source and the transitive axiom reports. The second pass adds 11 modules with 27 named checks, including two explicit type comparisons. These counts measure proof work, not additional complete conjectures. All 18 local modules use Lean 4.34.1 with [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/91804c04e56b45f7b1a8c398737b9df77a3118d8) and [Mathlib](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) pinned.

| Rows | Lean results |
|---|---|
| 4 | [The square count and the obstruction for square quotients larger than four](Proofs/SquareQuotient.lean) |
| 48–49 | [The two-prime-power case](Proofs/TwoPrimePowers.lean) and [equivalence of the two original conjectures](Proofs/PrimitiveReduction.lean). A [separate Lean run](replay/SmallCore.md) proves both restricted statements through three repeated primes. |
| 138 | [Infinitely many unit differences if and only if infinitely many terms are powers of two](Proofs/HalfFibonacci.lean) |
| 144–145 | [Both original conclusions from the adjacent-pair bound](Proofs/CollatzBoth.lean) and [the third conjecture from the individual bound](Proofs/CollatzResidue.lean). These statements have explicit unproved hypotheses. |
| 221 | [Simultaneous necessary primes](Proofs/ConsecutiveOrders.lean) and [the exact obstruction at order 32,158,935](Proofs/ConsecutiveCutoff.lean) |
| 323 | [Squarefree product identity and exclusion for even prime counts at least four](Proofs/SquarefreeDivisor.lean) and [divisibility by exact prime powers](Proofs/WeightedDivisibility.lean) |
| 324 | [All prime powers, including the construction direction](Proofs/WeightedDifference.lean) |

The independent arithmetic bounds in the first table can be stronger than the Lean results. In particular the size bound for rows 48–49, the density estimate in row 137, the full two-prime classification in row 323 and the three-prime computation in row 324 are outside the Lean audit.

## Computation and scope

The [combined rerun](verification/finite-recheck.txt) matched the output records from all 19 programs linked by the [371 rows](progress.csv). The [batch checker](verification/recheck.py) compares the full output of each program, adding the row labels for individual.txt. Some checks are finite experiments or numerical approximations. They do not by themselves establish the general statements.

| Problem | Reproducible calculation | Output |
|---|---|---|
| A000224 | [C++ and GMP](certificates/prime_support.cpp) · [Python reference](certificates/repeated.py) | [9,869,974 Pell solutions](verification/prime-support.txt) · [Three factors in Python](verification/support-python.txt) |
| A063880 | [Exact rational intervals](certificates/verify_63880.py) | [Cases](certificates/verify_63880.txt) |
| A063880 | [Adaptive exponent intervals](certificates/adaptive_63880.py) | [Additional prime supports](certificates/adaptive_63880.txt) |
| A063880 | [Fraction cross-check](certificates/cross_63880.py) | [Odd cases through five primes](certificates/cross_63880.txt) |
| A063880 | [Core search](certificates/core_bound.py) | [Dynamic program](certificates/core_bound.txt) · [Closed formula](certificates/core_formula.txt) |
| A120424 | [Block identities](certificates/check_half_fibonacci.py) | [Test log](certificates/half_fibonacci.log) |
| A153330 | [Integer and rational checks](certificates/check_collatz_gaps.py) | [Finite record and exceptional pairs](certificates/collatz_gaps.log) |
| A228425 | [Order sieve](certificates/consecutive_sieve.cpp) · [Sharp cutoff](certificates/cutoff.py) | [Rejections](certificates/consecutive_sieve.txt) · [Trial division](certificates/cutoff.txt) |
| A245211 | [Two-prime cross-check](certificates/two_support.py) | [529 exponent pairs](certificates/two_support.txt) |
| A245211 | [Cycle verifier](certificates/squarefree_cycles.py) · [Primality certificates](certificates/multipliers.json) | [Odd counts up to 103](certificates/squarefree_cycles.txt) |
| A245212 | [Exponent boxes](certificates/odd_support.py) | [15,528 terminal boxes](certificates/odd_support.txt) |
| A245212 | [Independent ordered calculation](certificates/ordered.py) | [66,474 ordered pairs](certificates/ordered.txt) |

From the repository root, run the following with assertions enabled and GMP and SymPy installed.

```sh
cd certificates
g++ -std=c++17 -O3 -fsanitize=undefined prime_support.cpp -lgmpxx -lgmp -o /tmp/oeis-support
/tmp/oeis-support 4
python3 repeated.py 3
python3 verify_63880.py
python3 adaptive_63880.py
python3 cross_63880.py
python3 core_bound.py 30
python3 core_bound.py 30 --formula
python3 check_half_fibonacci.py
python3 check_collatz_gaps.py
g++ -std=c++17 -O3 consecutive_sieve.cpp -o /tmp/oeis-sieve
/tmp/oeis-sieve 1000000000
python3 cutoff.py
python3 two_support.py
python3 squarefree_cycles.py
python3 odd_support.py
python3 ordered.py
```

All ten results above retain their original hypotheses. Arithmetic verifiers, written arguments and Lean proofs have different scopes. An external estimate used in the Collatz argument is an explicit mathematical dependency. The calculations cover the finite pieces listed in the [note](certificates/CollatzBoth.md). No priority claim is made.

The [39 separate arithmetic controls](verification/controls/README.md) test a witness search method. They are outside the OEIS count.

## Sequential research checkpoint (16 December 2026)

- [Rows 41–45](research/2026-12-16-batch-041-045.md): row 41 previously verified; rows 42–45 partial.
- [Rows 46–50](research/2026-12-16-batch-046-050.md): five partial results, with exact reproducible computations.
- Continue with rows **51–55**. This research pass covers rows 1–50 in sequence according to the existing batch records. The baseline ledger remains intact; these new reports do not increase the complete Lean count of 28. No new upstream submission was made because the advances are partial and row 41 already has an open proposal.

- [Rows 51–55](research/2026-12-16-batch-051-055.md): four partial results; row 55 previously verified refutation, related upstream PR confirmed open. Sequential checkpoint supersedes the earlier next-batch note: continue with **56–60**. Complete certified count remains 28.

- [Rows 56–60](research/2026-12-16-batch-056-060.md): five partial results; exact irreducibility through dimension 80 and spectral ordering through 200; independent primality certificates and a bounded cyclotomic square-divisibility search. The cited August 2026 result for A070518 proves the old example, not the next index. Continue with **61–65**. Complete certified count remains 28.

- Rows 61–65: the preceding conversational report described work on A071524 and A071532, but its source file and code were not persisted (404 on 16 December). Retain as reported, not independently replayed; baseline progress.csv records remain intact. Do not silently treat the large experimental claims as verified. Recover the previous code when available.
- [Rows 66–70](research/2026-12-16-batch-066-070.md): five partial advances, exact digit checks, divisor-sum exclusions, 2499 Proth certificates, irreducibility argument. No new complete Lean result. The next sequential batch is **71–75**; rows 71–73 have existing verified replays and proposals. Count remains 28.

- [Rows 71–75](research/2026-12-16-batch-071-075.md): three previously verified external proofs (71–73), checked against the existing replay ledger and open PRs; two partial advances (74–75), including exact enumeration of 80070 proper prime powers through 10^12 and 2199 primorial-denominator equalities through 20000. No new complete Lean result; count remains 28. Continue with **76–80**. Row 61–65 reproducibility gap remains.

- [Rows 76–80](research/2026-12-16-batch-076-080.md): five partial advances; 307 additional bounded Proth primality certificates, exponent reduction for palindromic powers, exact Fermat compositeness checks for 34 cyclotomic candidates, and termination for all two-prime supports with prime-index gap at most six. No new complete Lean replay or upstream PR; count remains 28. Continue with **81–85**. The earlier unpersisted 61–65 reproduction gap remains.

- [Rows 81–85](research/2026-12-16-batch-081-085.md): row 81 has a full written implication from four exponentials to Benford, linked to the externally kernel-checked December 2026 result; the end-to-end Lean bridge remains pending and is not included in the certified total. Row 84's existing certified witness was independently reproduced; rows 82, 83 and 85 have partial results (5042 two-block prime witnesses, 49878 square intervals independently checked, and exact prime-gap score through 10^8). No new upstream PR. Certified count remains 28. Continue with **86–90**; the earlier 61–65 reproduction gap remains.

- [Rows 86–90](research/2026-12-16-batch-086-090.md): five partial results; independent prime-gap sieve through 10^9, upper bound obstruction 3608 and no new negative scores; exact harmonic gcd witnesses for all odd primes through 311 (both target indices for 62 primes >=5), and modular Fibonacci invariants with iteration through 10^8. No new complete Lean result; count remains 28. Continue with **91–95**. The earlier unpersisted 61–65 reproduction gap remains.

- [Rows 91–95](research/2026-12-16-batch-091-095.md): row 92 prior certified external proof by waspflannel, exact source and historical axiom ledger reviewed; four partial advances, including 483 proper divisor certificates for even indices of A100474 through 1200, 63 prime terms verified for published A101779 witnesses through n=13, 90194 modular exclusions for A102847 through 100000 (new-to-this-pass modulus 593 filter), and 4999997 odd-odd Lemoine witnesses. No new complete Lean result; count remains 28. Continue with **96–100**. Earlier 61–65 reproduction gap remains.

## Focused pilot (16 December 2026), batch 1

- [Pilot report](research/2026-12-16-pilot-01.md): selected rows **27–28** (A034693), already supported by the pinned external proof/refutation, rather than filling the batch with open searches. The prior 28 complete independent replays remain unchanged. Added an isolated exact-type and axiom replay; [CI run 49867293246](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/49867293246) was in progress at reporting. Next pilot batch: inspect that run and logs, resolve submission gates, and only add other well-supported candidates if appropriate. No upstream submission. The sequential row-96 checkpoint and earlier row 61–65 reproduction gap are retained.

## Focused pilot, batch 2 (17 December 2026)

[Report](research/2026-12-17-pilot-02.md): bounded review of rows 81 and 104 and publication requirements for the already certified rows 27–28. No new complete result; ledger remains 30/371 (19 proofs, 11 refutations). Prefer on-demand batches while usage is constrained. Sequential checkpoint row 96 and all earlier records retained.

## Targeted research, 20 December 2026

[Row 96: A103662 fixed-suffix obstruction](research/2026-12-20-a103662-suffix-obstruction.md). Recovered and verified the original ZIP against the repository snapshot. Excluded every odd base and every multiple of ten; proved that arbitrarily long zeroless suffixes are possible, so fixed-suffix modular sieves cannot settle the remaining even-base case. Exact finite checks passed; Lean certification pending. Count remains 30/371. Next sequential row: 97. A034693 attribution PR #10692 confirmed merged; proof registration remains separate.

## Targeted revisit, 20 December 2026 — row 19

[Exact A007406 p-adic tree certificate](research/2026-12-20-a007406-padic-tree.md). For all composite n, no prime p<100000 dividing n can divide the numerator of S_(n-1). The proof combines a universal pruning lemma, the exact root scan of 454386942 residues and the exhaustive verification of 33693 children of the only three surviving roots. Thus the conjecture holds for every n>3 with prime factors below 100000, without a bound on n, and for all prime n>3. The unrestricted prime range and Lean certification remain open. Current upstream snapshot comparison and external proof triage did not establish a new full exact target. Certified total remains 30/371; sequential checkpoint row 97 preserved.

## Immediate focused run, 20 December 2026 — row 196

[External A217785 irreducibility proof and exact-type adapter](research/2026-12-20-a217785-external-proof.md). Theorem by TheSil covers the reciprocal polynomial; the explicit index shift n+1 and coefficient reversal give the exact frozen/current target. [CI run 50605230011](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50605230011) is in progress; source audit passed, compilation and axiom audit pending. Do not count as a new certification until logs pass. Total remains 30/371. Next sequential row 97 preserved.

## Immediate continuation, 20 December 2026

[First CI run 50605230011](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50605230011) built the complete external Proof module successfully (8707 jobs, 104 seconds for Proof). Both external irreducibility theorems reported only propext, Classical.choice and Quot.sound. Bridge.lean failed in three places: coefficient of finite sum, reflexive cast equality, and nonzero constant coefficient. The resulting exact_row196 axiom report included sorryAx and was rejected. [Correction 3b2af7d](https://github.com/AItoBit/OEIS-enunciados-abiertos/commit/3b2af7d6b29d5d6c2e573983c8d363887fac33c3) addresses the three actual errors using explicit finite-sum reasoning, reflexivity and positivity. [Second CI run 50607999605](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50607999605) is queued at inspection. No successful exact bridge audit is claimed yet. Equipo IA 100 group 09 loaded; virtual checks 86, 88, 89 applied to the exact type, failed lemmas and actual axiom output. Current upstream PROOFS.md was checked again. No new PR; exact certification remains pending. Total stays 30/371. The campaign was resumed on a six-hour cadence at the user's request.

## Focused batch, 20 December 2026 — rows 97–98 and row 196 reconciliation

[Report](research/2026-12-20-batch-097-098.md): A104320 has a stronger external finite bound and a written zero-density consequence; A105020 has a written equivalence to binary Goldbach, with its endpoint rigidity lemma independently [kernel-checked](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50622390850) on Lean 4.34.1. Both remain partial. Row 196's [exact successful replay](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50607999605/job/156157653713) is reconciled in the main ledger: 31/371 (20 proofs, 11 refutations), with original proof credited to TheSil. No additional full certification in this batch. The next sequential checkpoint is **99**. No duplicate or premature upstream PR; earlier 61–65 reproducibility gap preserved.

## Targeted continuation, 20 December 2026 — rows 334–335

[Local universality of nine unlisted A255916 candidates](research/2026-12-20-a255916-local-universality.md). Written proof of surjectivity modulo every positive integer, with the exact mixed index domains, plus 72 executed residue-set checks. For (5,3,57), global equality reduces to a specified ternary quadratic coset with a nonnegative-index constraint. Neither conjecture is settled and no Lean certification was performed. Total remains 31/371; sequential checkpoint 99 preserved.

## Sequential continuation, 20 December 2026 — rows 102–103

[Report](research/2026-12-20-batch-102-103.md): A105751 has a written factorial lower bound and exact normalized liminf 1 along nonzero terms, with a matching subsequence among indices p^e-1 and p^e+1. A107247 has exact modular periods for 2,3,5 and prime-index upper density at most 2343486/44433571. Both are partial; the executed arithmetic certificates are not Lean proofs. Total remains 31/371. Next sequential checkpoint **104** (A108129); earlier 61–65 reproduction gap retained.

## Sequential continuation — 20 December 2026, rows 117, 119–120

[Report](research/2026-12-20-batch-117-120.md). A111114: exact sieve to index 1,000,000, 653 drops including 283 beyond 100,000, and a written proof that sufficiently late drops have size one. A113010: exact GMP enumeration excludes all additional fixed points below 10^100000. A113213: finite-distance obstruction certified by [CI 50656624246](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50656624246), with only the three standard axioms. The full targets remain open. Row 118 is already certified. Three new partial entries; **31/371** complete. Next sequential checkpoint **121**.
