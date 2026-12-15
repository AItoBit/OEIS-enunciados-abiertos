# A sparsity theorem for the orders in OEIS A228425, conjecture 2

The statement in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/228425.lean)
asks whether the orders $k\ge3$ that work for **all** totals $n>1$ are exactly
$3,39,99$. The following result bounds all possible orders, without assuming
that any of those three works. It is a written partial proof.

## Theorem

Fix $0<\alpha<1/2$ and let $r=\lfloor(\log X)^\alpha\rfloor$.
The number of integers $3\le k\le X$ for which **each** total
$3\le n\le r+2$ has a positive split $n=x+y$ with $P_k(x)+P_{k+1}(y)$ prime
is at most
$$
X\exp\left(-(1-2\alpha-o(1))(\log X)^\alpha\log\log X\right)
\qquad (X\to\infty).
$$
In particular the sum of reciprocals of the orders working for all totals
converges. This conclusion allows an infinite, sufficiently sparse set.

## Distinct linear forms

Put $T(x)=x(x-1)/2$. For a given split the prime test concerns
$$
L_{x,y}(k)=ak+b,\qquad a=T(x)+T(y),\qquad b=x+y-2T(x)-T(y).
$$
For $x+y\ge3$ we have $a\ge1$ and
$L_{x,y}(k)=a(k-2)+x+y+T(y)>a$ when $k\ge3$. Consequently a form
with $\gcd(a,b)>1$ cannot take a prime value here.

The pair $(a,b)$ uniquely determines $(x,y)$ even when the total varies.
Indeed $y=a+b+T(x)-x$ is nondecreasing in the positive integer $x$ for
fixed $a,b$, while $T(x)$ is strictly increasing. Two distinct choices
of $x$ would give different $T(x)+T(y)$, a contradiction.

Choose one split for each of the $r$ totals. There are at most
$(r+1)!$ choices, since the total $n$ permits $n-1$ positive splits.
For any choice not already excluded, all $r$ coefficient pairs are
primitive and distinct with positive leading coefficients. Therefore
their pairwise determinants are nonzero. The absolute values of all
leading coefficients and determinants are smaller than
$w=100(r+2)^4$ because $a\le(r+2)^2$ and $|b|\le3(r+2)^2$.
For every prime $p>w$ the chosen forms thus vanish on exactly $r$
distinct residue classes modulo $p$ in total.

## A uniform upper sieve

Write $U=\log\log X$. Take the even integer $H=2\lceil20rU\rceil$
and $z=X^{1/(4H)}$. We may take $X$ so large that $w<z$.
Since every form exceeds $k-2$, for integers $k>z+2$ simultaneous
primality requires avoiding these residue classes at all primes
$w<p\le z$. The at most $z+2$ smaller integers can be counted separately.

For a fixed choice of splits, let $E_p$ be the event that an integer
$1\le k\le X$ lands in one of those $r$ classes modulo $p$.
For a set $J$ of $j$ primes in this interval, the Chinese remainder theorem
shows the number in all those events is
$$
X\prod_{p\in J}(r/p)+R_J,\qquad |R_J|\le r^j .
$$
Indeed there are $r^j$ residue classes modulo the product, each with
count differing from its predicted length by at most 1.

Apply inclusion–exclusion through the even level $H$ to upper-bound
the count avoiding all events. The accumulated absolute error is at most
$(H+1)(rz)^H=X^{1/4+o(1)}$, as $H\log r=o(\log X)$.
The main term divided by $X$ is at most
$$
\prod_{w<p\le z}(1-r/p)+\frac{\lambda^{H+1}}{(H+1)!},
\qquad \lambda=r\sum_{w<p\le z}\frac1p.
$$
For clarity, inclusion–exclusion through levels $H$ and $H+1$ bounds
the avoidance indicator above and below. For an outcome in $t\ge1$
events the alternating sum through level $h$ is
$(-1)^h\binom{t-1}{h}$, and for $t=0$ it is 1. Applying the same bounds
to independent events of probabilities $r/p$ places the product between
these two main sums. Their difference is the elementary symmetric sum
of degree $H+1$, at most $\lambda^{H+1}/(H+1)!$.

Here are elementary estimates sufficient to evaluate $\lambda$.
For $v\ge3$,
$$
\log\log v-O(1)\le\sum_{p\le v}\frac1p
\le e\log(1+\log v).
$$
For the lower bound expand $\prod_{p\le v}(1-1/p)^{-1}$, which
contains the harmonic sum through $\lfloor v\rfloor$, take logarithms,
and bound all higher-power terms by the convergent sum
$\sum_{j\ge2}1/(j(j-1))$.
For the upper bound put $s=1+1/\log v$ and use
$1/p\le e/p^s$ for these primes, followed by
$\sum_{p\le v}p^{-s}\le\log\prod_{p\le v}(1-p^{-s})^{-1}
\le\log\sum_{n\ge1}n^{-s}\le\log(1+1/(s-1))$.

As $\log\log z=(1-\alpha)U-O(\log U)$ and
$\log\log w=O(\log U)$, these estimates imply
$$
(1-\alpha-o(1))rU\le\lambda\le3rU.
$$
The product is at most $\exp(-\lambda)$. By
$j!\ge(j/e)^j$ (integrate $\log t$ from 1 to $j$), the remainder
is at most $(3e/40)^{H+1}\le\exp(-40rU)$.

All estimates are uniform over choices of splits. Finally,
$\log((r+1)!)\le(r+1)\log(r+1)=(\alpha+o(1))rU$.
Taking the union over these choices proves the theorem, since their
combined error is $X^{1/4+o(1)}$ and $z=X^{o(1)}$.

To see the reciprocal-sum claim, group integers into intervals
$[2^j,2^{j+1})$. For all sufficiently large $j$, the contribution
from each interval is bounded by $2\exp(-c_\alpha j^\alpha)$ for
some $c_\alpha>0$, a summable sequence.

## What remains

The theorem excludes all but a sparse set of possible orders.
Even a single additional order working for every total would refute the
classification. Neither the exclusion of every additional order nor the
unbounded positive direction for the three proposed orders follows here.

## Exact result for the first billion orders

A finite test gives the sharp equivalence, for $3\le k\le10^9$,
$$
\left(\text{every total }2\le n\le32\text{ admits a prime split}\right)
\iff k\in\{3,39,99\}.
$$
The necessity holds for all totals in the conjecture within this order range,
since a successful order must pass each of the tests.

The computation in `consecutive_sieve.cpp` excludes 999,999,995 orders.
For $k\ge8$ and $n\ge3$ each sum is greater than 7. Modulo 210 it depends
only on $k\bmod210$ by the integer linear form above. Discarding classes
in which, for some $3\le n\le6$, every candidate shares a prime factor
with 210 leaves the 14 residues
$$
9,15,39,57,69,99,105,135,147,165,177,189,195,207.
$$
The remaining orders and the small cases are tested individually. Each
failed split has a proper divisor or violates Fermat's congruence
$2^{v-1}\equiv1\pmod v$ for the odd value $v$. Passing that test
does not certify primality. The recorded rejection table shows that,
despite allowing the program to continue to 120, every excluded order
was rejected by total 32. The order of rejection is affected by the
initial residue sieve, so these counts do not classify least failures.

The independent program `cutoff.py` uses trial division to verify prime
witnesses for the three surviving orders for $2\le n\le32$.
It also records prime witnesses for $k=32158935$ through $n=31$
and a proper divisor for every split at $n=32$ for that order.
Thus no smaller cutoff can give the same equivalence in this range.

Reproduce the two computations in this directory.

```sh
g++ -O3 -std=c++17 consecutive_sieve.cpp -o consecutive_sieve
./consecutive_sieve 1000000000
python3 cutoff.py
```

The recorded outputs are `consecutive_sieve.txt` and `cutoff.txt`.
These computations are separate from the Lean argument for the necessary
simultaneous prime conditions and from the written asymptotic proof.
