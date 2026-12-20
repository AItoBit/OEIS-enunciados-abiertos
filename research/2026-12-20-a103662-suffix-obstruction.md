# OEIS A103662, row 96 — fixed-suffix obstruction

20 December 2026. Status: partial mathematical result, not a full solution or a Lean-certified theorem.

## Inventory and scope

The original uploaded ZIP was recovered. SHA-256: c9dceaf26bdb76f68504c5964527117ade4257fe96db586ed8fbd14b6bf9fff4. It contains 228 Lean modules, 371 unique declarations in the complete index and 368 unique declarations in the initial work queue. The complete index and the A103662 module have Git blob IDs d067513f12afe489d068e05e1659d068dbba5dbc and 117cb2cb03498fde07275cc37b42484548eede95 respectively, identical to the archived repository copies. The 371 ordered declaration IDs also match progress.csv. The ledger currently records 19 verified proofs, 11 verified refutations, 31 partial results, 2 conditional results and 308 unresolved entries before this note.

Frozen statement: [OeisA103662.conjecture.variants.a_40](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/103662.lean#L124), asserting that no natural b>1 has a zeroless decimal 40th power. [OEIS A103662](https://oeis.org/A103662), Hasler's 8 March 2014 comment. The current upstream variant remains open. PR [#9951](https://github.com/google-deepmind/formal-conjectures/pull/9951) was merged but proves the distinct existential conjecture using exponent 10000, not exponent 40. The previous finite search through base 100000 is not repeated.

## 1. Exclusion of three classes of bases

If 10 divides b, the units digit of b^40 is zero. If gcd(b,10)=1, Euler's theorem gives b^40 congruent to 1 modulo 100, because phi(100)=40. Its last two digits are 01. If b is odd and divisible by 5, then b^40 is 1 modulo 16 and 0 modulo 625. By CRT it is 625 modulo 10000, so its last four digits are 0625. Since b>1 implies b^40>10000, leading padding is not an issue.

Consequently any counterexample must be even and coprime to 5 (the classes 2,4,6,8 modulo 10).

## 2. No fixed number of trailing digits can prove the remaining claim

Proposition: for every k>=1 there exists b>1, even and coprime to 5, such that all k trailing decimal digits of b^40 are nonzero. This is not a counterexample to the original conjecture: it says nothing about the other digits.

First, for every k>=2 the image of the 40th-power map on units modulo 5^k is exactly the residues congruent to 1 modulo 25. Necessity follows from Euler's theorem modulo 25. For sufficiency use induction, with x=1 for k=2. Suppose x^40 agrees with a prescribed unit u modulo 5^k. For t=0,...,4 the binomial theorem gives

(x+t*5^(k-1))^40 = x^40 + 8*t*x^39*5^k (mod 5^(k+1)).

Indeed the quadratic term has a factor 5^(2k-1) since binom(40,2)=780 is divisible by 5; every term of degree at least three is divisible by 5^(3(k-1)). Both exponents are at least k+1 for k>=2. The coefficient 8*x^39 is a unit modulo 5, so exactly one t yields the desired lift. The lifted x is still a unit.

Second, construct a k-digit zeroless integer r_k divisible by 2^k and congruent to 1 modulo 25. Take r_2=76. If r_k exists, set r_(k+1)=r_k+d*10^k for a digit d in 1,...,9. Divisibility by 2^(k+1) holds exactly when r_k/2^k+d*5^k is even. Either parity is available among the nine nonzero digits, while 10^k is divisible by 25. Thus a lift always exists; the result still has exactly k+1 nonzero digits.

By the first lemma choose x with x^40 congruent to r_k modulo 5^k. By CRT choose b congruent to x modulo 5^k and 0 modulo 2^k, with b>1. Then b^40 is congruent to r_k modulo both 5^k and 2^k, hence modulo 10^k. This proves the proposition for k>=2; k=1 follows from k=2.

In particular, increasing a fixed trailing-digit sieve cannot eliminate all integer bases. One needs a global argument relating the suffix to the remaining digits, or an actual zeroless power. The proof also shows that using more suffixes only produces stronger finite restrictions, not a universal exclusion. No priority claim: the related public reduction ecosystem was checked by the exact identifier; one existing helper proves a prefix-cover subgoal, not this complete target.

## 3. Exact finite sanity checks

Executed with Python 3 and assertions enabled:

```python
from math import gcd
R = [76]
print(2,len(R),min(R))
for k in range(3,10):
    M = 10**(k-1)
    R = [r+d*M for r in R for d in range(1,10)
         if (r+d*M) % 2**k == 0]
    assert all(r%25 == 1 and '0' not in str(r)
               and len(str(r)) == k for r in R)
    print(k,len(R),min(R))
assert {pow(b,40,100) for b in range(100)
        if gcd(b,10)==1} == {1}
assert {pow(b,40,10000) for b in range(10000)
        if b%2 and b%5==0} == {625}
for k in range(2,8):
    m = 5**k
    assert {pow(b,40,m) for b in range(m) if b%5} == set(range(1,m,25))
print("all exact checks passed")
```

Output (k, suffix count, smallest suffix):

```
2 1 76
3 5 176
4 22 1376
5 99 11776
6 445 112576
7 2003 1112576
8 9014 11115776
9 40563 111115776
all exact checks passed
```

The suffix count is for the constructed subset divisible by 2^k and congruent to 1 modulo 25. It is not the number of zeroless full powers. The lifting argument, not this bounded experiment, proves the proposition for arbitrary k.

## 4. Verification, plugins and submissions

All nine requested plugin skills were accessible; their workflows were coordinated sequentially. Equipo IA 100 group 09 was read and its virtual perspectives 86, 88 and 89 used for exact-target comparison, identifying the first missing lemma and separating written proof from kernel certification. No independent agents or real researcher participation are claimed. Lema dependency audit and RSI obligation ranking returned successfully; their outputs identify the remaining even-base case as unresolved and do not certify mathematical claims. Lean and Lake were not found in the local runtime; no Lean compilation or new axiom audit was performed.

The existing A034693 PR [#10692](https://github.com/google-deepmind/formal-conjectures/pull/10692) is now confirmed merged. Reviewer feedback and the final revised contribution establish that it credited Ordowski and Greathouse, not that the upstream repository accepted the proof or changed the conjecture categories. The separate [successful exact-type CI](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/49867293246) for the two A034693 declarations remains valid. Bounded searches for Palomar entries for A034693 and the three already-certified external candidates A100800, A113258 and A160324 found no matching indexed results; absence is not established. No duplicate PR, no new registry claim, and no new upstream PR or CI run. A103662 remains partial, with a precise global obstruction.

Next sequential checkpoint: row 97. The count of complete certified declarations remains 30/371. No other research campaign or periodic schedule was changed.
