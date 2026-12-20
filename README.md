# OEIS in Lean 4

[**All 371 declarations**](PROGRESS.md) · [Formal Conjectures submissions](SUBMISSIONS.md) · [Second pass](SECOND-PASS.md) · [CSV](progress.csv) · [Original index](snapshot/INDICE.md) · [Lean checks](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/workflows/lean.yml)

This project tracks 371 distinct declarations from 228 modules in the [12 December 2026 snapshot of Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS). Each row links to the statement, gives a mathematical observation or a remaining obstacle and records related work where available.

## Results as of 20 December 2026

**31 of 371 statements have a complete Lean result reproduced here.** There are 20 proofs and 11 refutations. The [historical checks](replay/README.md) and [three independent exact replays](replay/independent-exact.json) record credits, pinned sources and successful build/axiom logs. Our shorter proof for row 147 settles the same statement and is counted once. The [18 local proof files](Proofs/) also contain partial results, which do not add to the total.

The total includes [row 276](replay/Row276.md), for which seven Lean modules cover 7,587 indices. The combined proof is checked against the exact original proposition. The three A234360 counterexamples were discovered by Dev Pratap Singh. The other 340 rows have no full proof or disproof certified in this review. A status here describes the evidence collected for the supplied snapshot. It does not determine the current state of the literature.

Every row has a mathematical note, a reproducible program and a link into its output. Some programs check only small cases or approximate a quantity. The [reproduction guide](certificates/README.md) explains what was measured. The [combined rerun](verification/finite-recheck.txt) reproduced all 19 recorded outputs for the 371 entries. Use [the batch checker](verification/recheck.py) to rerun all 19 programs linked by the ledger. Run `python3 verification/validate.py` from the root to check the ledger, proof hashes and result counts.

## A157237

[Formal Conjectures PR #10563](https://github.com/google-deepmind/formal-conjectures/pull/10563) refutes the proposed list of zeros using [TheWaler's counterexample](https://lefttosolve.com/p/OeisA157237.conjecture). At $n=333811606269876$ the target is $667623212539751$. Bounding the exponents leaves 2,205 pairs. Exactly 549 have a positive remainder congruent to 1 modulo 6. One product gives a proper common divisor with each such remainder.

[Standalone Lean proof](Proofs/Counterexample.lean) · [Proposed module](upstream/157237.lean) · [Axiom report](verification/lean.txt) · [Arithmetic check](certificates/verify_157237.py)

## Selected results

| Row | What the argument establishes | Evidence |
| ---: | --- | --- |
| 4 | Excludes composites with up to four distinct primes and squarefree products of five primes by exact integer enumeration. | [Repeated factors](certificates/RepeatedFactors.md) · [Squarefree case](certificates/SquareCounts.md) · [Enumeration](verification/square-count.txt) |
| 13 | A 29-mark Golomb ruler of length 623 and an elementary lower bound of 576. Optimality is unresolved here. | [Marks and argument](certificates/Results.md) |
| 27–28 | The proposed big-O estimate is equivalent to boundedness of the ratio. The separate exact replay refutes Big O and proves the ratio unbounded. | [Lean equivalence](Proofs/Bounds.lean) |
| 48–49 | The only primitive term through $10^{30}$ is 108. Any odd primitive term has at least six prime bases. | [Bounded theorem](certificates/CoreBound.md) · [Unbounded exclusions](certificates/A063880.md) · [Lean equivalence](Proofs/PrimitiveReduction.lean) · [Lean through three repeated primes](replay/SmallCore.md) |
| 55 | A sieve argument refutes the lower bound for prime sums of two squares. | [Written argument](certificates/A069004.md) |
| 84 | The prime-gap score is positive at index 261150. | [Two sieves](certificates/score.py) |
| 114 | The harmonic-number quotient misses 81. | [Written argument](certificates/HarmonicObstruction.md) |
| 127 | A period-360 covering excludes an odd distance to the next odd semiprime. | [Certificate](certificates/Semiprime.md) |
| 153 | A Pell recurrence yields infinitely many polygonal orders with infinitely many exceptions. | [Written extension](certificates/PolygonalObstruction.md) |
| 181 | A duplication argument gives the numerator congruence for primes congruent to 2 modulo 3. | [Written argument](certificates/A208425.md) |
| 224 | Lean proves the forward implication for all 748 pairs. The 717 excluded pairs fail by $n=39$. The 31 survivors [pass through one million](verification/survivors.csv). Sufficiency for all inputs remains open here. | [Proof](Proofs/Exclusions.lean) · [Classification](certificates/polygonal_pairs.py) |
| 275–277 | Independent compositeness tests for the three counterexamples by Dev Pratap Singh. | [GMP verifier](certificates/verify_234360.cpp) |
| 323 | For any fixed number of distinct primes, all exponents and primes are effectively bounded. With at most two primes, 21 is the sole fixed point. | [Proof](certificates/FixedSupport.md) · [Squarefree case](certificates/squarefree_cycles.md) |
| 324 | The power-of-two characterization holds for all numbers with at most two distinct primes and all odd numbers with at most three. | [Proof](certificates/WeightedDifference.md) · [Lean prime powers](Proofs/WeightedDifference.lean) |
| 343 | The triple $(18,38,18)$ fails at $822335$ and its multiples by powers of four. The base case uses exhaustive integer arithmetic. | [Descent](certificates/arguments.md) · [Base case](certificates/verify_261876.py) |

See the [mathematical review](certificates/review.md) for dependencies and limitations. Several results were known. The notes identify the prior work used. This project uses AI-assisted research and formalization.

## Reproducing the checks

- With Git, elan and Python available, run `bash scripts/check.sh` at the repository root. It builds the relevant modules at [the pinned upstream revision](https://github.com/google-deepmind/formal-conjectures/commit/91804c04e56b45f7b1a8c398737b9df77a3118d8), tests each independent proof and rebuilds the proposed A157237 module. The axiom audit allows only `propext`, `Classical.choice` and `Quot.sound`.
- The [external replay](.github/workflows/replay.yml) uses the **original** snapshot. It compares the bytes of the imported target modules, compiles [pinned third-party proofs](https://github.com/lefttosolve2/open-math-agents/tree/80923aae55844ff7b63c78eaec6ea74f63ca0f70/proofs) individually and checks the type and transitive axioms of a wrapper for each result. A successful audit job merely means that the audit finished. Each row has its own outcome.
- The [calculation directory](certificates/) contains independent checks. Run the Python scripts with Python 3.11 and SymPy 1.14, with assertions enabled. Use a C++17 compiler and GMP for the compositeness checks. Numerical searches over bounded intervals leave all larger inputs undecided unless the accompanying argument proves a reduction.

The [archived modules](snapshot/FormalConjectures/OEIS) include original conjecture placeholders. They are excluded from the count of verified results. Upstream files retain their original notices and [Apache 2.0 license](LICENSE).
