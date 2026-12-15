# Two partial Lean proofs for A063880

[Compiler record](../verification/small-core.txt) · [Lean job](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/49497950606/job/152380750185) · [Final Lean steps](SmallCore.lean.in)

The [original module](../snapshot/FormalConjectures/OEIS/63880.lean) asks for a congruence and a uniqueness theorem for the positive integers satisfying $\sigma(n)=2\sigma^*(n)$. A primitive term has no proper divisor in the sequence.

| Row | Checked result | Remaining case |
|---|---|---|
| 48 | `Replay.congruence_small` proves $n\equiv108\pmod{216}$ if at most three distinct primes $p$ satisfy $p^2\mid n$. | At least four distinct primes occur at least twice. |
| 49 | `Replay.primitive_small` proves $n=108$ for a primitive term with at most three distinct prime divisors. | Primitive terms with at least four distinct prime divisors. |

These statements have no size limit. They are restricted by prime counts. Neither is included in the 28 complete results. The [calculation through $10^{30}$](../certificates/CoreBound.md) and [additional interval exclusions](../certificates/A063880.md) are separate from this Lean check.

## Proof and attribution

1. We specialize [PanPapag's reduction](https://github.com/lefttosolve2/open-math-agents/blob/80923aae55844ff7b63c78eaec6ea74f63ca0f70/reductions/OeisA63880.unique_primitive_108.R1.lean) to primitive terms with at most three prime bases. It credits desenyon for the unitary-divisor decomposition. The specialization removes the large-support assumption because four or more prime divisors would contradict the new cardinality bound.
2. [Alewawa's three-prime proof](https://github.com/lefttosolve2/open-math-agents/blob/80923aae55844ff7b63c78eaec6ea74f63ca0f70/proofs/OeisA63880.unique_primitive_108.R1.H1.lean) supplies the remaining case. This gives the restricted uniqueness theorem.
3. By strong induction every term has a primitive divisor $d$. Every prime of $d$ divides $d$ at least twice by the original powerful-number lemma. Consequently the primes of $d$ belong to the set of repeated primes of $n$. If this set has at most three elements then $d=108$, so $108\mid n$. Our [exclusion of multiples of 216](../Proofs/PrimitiveReduction.lean) now gives the congruence.

## Reproduction

The [workflow](../.github/workflows/small-core.yml) checks the source module against the original snapshot, fetches both external files at the pinned revision and builds with Lean 4.33.1. The [assembly script](small_core.py) checks their digests, makes the three indicated replacements in the parent reduction and places the proofs in one file. It removes the redundant imports and includes the local proofs. The assembled file has three documentation warnings from combining module comments. Both theorems use only `propext`, `Classical.choice` and `Quot.sound`.

To reproduce the run locally, place the pinned Formal Conjectures checkout in `.upstream` and the Open Math Agents checkout in `.oma`. From the project root run

```sh
cd .upstream
lake exe cache get
cmp FormalConjectures/OEIS/63880.lean ../snapshot/FormalConjectures/OEIS/63880.lean
lake build 'FormalConjectures.OEIS.«63880»'
lake env python3 ../replay/small_core.py
```

The generated file is `.upstream/SmallCore.lean`. Its SHA-256 digest and the transitive axiom reports should match the compiler record.
