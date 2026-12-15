# A245212 on numbers with few prime divisors

[OEIS A245212](https://github.com/oeis/oeisdata/blob/main/seq/A245/A245212.seq) · [Row 324](../snapshot/FormalConjectures/OEIS/245212.lean#L59) asks whether
$$
n\tau(n)-\sum_{d\mid n,\ d<n}d\tau(d)=\sigma(n)
$$
holds exactly for powers of two. Here $\sigma(n)$ sums all divisors, and the difference is taken in the integers.

**Results.** This equivalence holds for every $n$ with at most two distinct prime factors. It also holds for every odd $n$ with at most three distinct prime factors. Exponents are unrestricted. A remaining counterexample must contain at least two odd primes when even or at least four when odd. The three-prime odd case uses an [exact rational verifier](odd_support.py). The other exclusions below are elementary.

## Normalization and prime powers

Let $F(n)=\sum_{d\mid n}d\tau(d)$, $S(n)=\sigma(n)$ and $T=\tau(n)$. The condition becomes
$$
F(n)+S(n)=2nT. \tag{1}
$$
All three functions are multiplicative, since divisors factor uniquely across coprime factors.
With $F_e(p)=\sum_{j=0}^e(j+1)p^j$ and $S_e(p)=\sum_{j=0}^e p^j$, put
$B_e=2(e+1)p^e-F_e(p)-S_e(p)$. Then
$$
B_0=0,\qquad B_{e+1}-B_e=(e+1)p^e(p-2).
$$
This proves the assertion for all prime powers and also includes $n=1$.

## Even numbers with one odd prime divisor

Write $n=2^a q^b$ with $a,b\ge1$ and $q$ an odd prime. Put
$U=F_a(2)=a2^{a+1}+1$ and $D=S_a(2)=2^{a+1}-1$.
Because $U+D=(a+1)2^{a+1}$, equation (1) becomes
$$
U F_{b-1}(q)+D S_{b-1}(q)=D b q^b.
$$
Modulo $q$ this gives $q\mid U+D$, so $q\mid a+1$.
The highest term on the left gives $q\ge U/D+1/b>a$, forcing $q=a+1$.
Now $U=(q-1)D+q$ and
$(q-1)F_{b-1}(q)=bq^b-S_{b-1}(q)$.
The left side therefore exceeds the right side by $qF_{b-1}(q)>0$.

## A necessary condition for odd numbers

Suppose now that $n>1$ is odd with $r\ge2$ prime factors $p_i$ of
positive exponents $e_i$. Write
$$
R=\prod_i\frac{p_i}{p_i-1},\qquad
x_i=\frac{1-p_i^{-(e_i+1)}}{e_i+1}.
$$
Summing the two geometric progressions (or multiplying out) gives
$$
\frac{F(n)+S(n)}{nT}
=R\left(\prod_i\left(1-\frac{x_i}{p_i-1}\right)+\prod_i x_i\right). \tag{2}
$$
If some $p_j-1\le2^{r-1}$, then $\prod_i x_i<x_j/2^{r-1}\le x_j/(p_j-1)$,
so the parenthesis is strictly less than 1. Thus (1) requires $R>2$.

Otherwise the parenthesis is less than $1+2^{-r}$. For $r=2$, the two primes are at least 5 and 7, and $(5/4)(7/6)(5/4)<2$.
For $r=3$ each prime is at least 7 and $(7/6)^3(9/8)<2$.
For $r\ge4$, $R\le\exp(r/2^{r-1})\le\exp(1/2)<7/4$,
where the last inequality follows by bounding the exponential series from degree two by a geometric series with ratio $1/6$.
Multiplication by $17/16$ still gives a value less than 2.
Consequently any odd solution with $r\ge2$ must satisfy $R>2$.

For $r=2$, $R\le(3/2)(5/4)<2$. For $r=3$ the first two primes must be 3 and 5,
since $(3/2)(7/6)(11/10)<2$ and $(5/4)(7/6)(11/10)<2$.
The last prime must be less than 16. This leaves 7, 11 or 13.

## All exponent triples on the three remaining supports

For each support, subtract $2/R$ from the parenthesis in (2).
The result is affine in each $x_i$ separately. For a fixed prime $p$, the function
$x(e)=(1-p^{-(e+1)})/(e+1)$ decreases strictly to zero, since it is a
constant times the average of $1,p^{-1},\ldots,p^{-e}$.
The program starts with the full exponent box $[1,\infty)^3$.
Each interval $[l,h]$ maps into $[x(h),x(l)]$ with $x(\infty)=0$.
Repeated linear interpolation shows that the sign on a box is strict
if the sign is strict at every vertex. When a vertex with a zero coordinate
gives equality, the same test still excludes all finite exponents if all
vertices have a common weak sign and all vertices with finite endpoints
have strict sign. Every finite point puts positive weight on at least one such vertex.

With two exponents fixed, solve the remaining affine equation exactly.
For a positive root $x$, a necessary condition is $e=\lfloor1/x\rfloor-1$,
since $1/x(e)=e+1+(e+1)/(p^{e+1}-1)$ and the last fraction belongs to $(0,1)$.
Also the reduced denominator is divisible by $p^{e+1}$, since the numerator
before cancellation is $p^{e+1}-1$. This excludes huge exponents immediately.
For the remaining candidates the verifier checks the rational identity directly.
A constant equation not already excluded or an exact hit would stop the program.

Every split replaces $[l,h]$ by two disjoint intervals with the same union.
The printed split limits are diagnostics. There is no upper cutoff on the
exponents searched. The program aborts on unresolved cases and requires assertions.

| Odd primes | Boxes excluded by strict signs | Boxes excluded by the affine calculation |
|---|---:|---:|
| 3, 5, 7 | 307 | 681 |
| 3, 5, 11 | 775 | 2,234 |
| 3, 5, 13 | 1,959 | 9,572 |

Run `python3 odd_support.py` from this directory. The [recorded output](odd_support.txt)
covers 15,528 terminal boxes. This calculation has not been formalized in Lean.

## Independent check by ordering the exponents

A [second verifier](ordered.py) orders the three exponents and tries each permutation of the primes. It bounds the first and second exponents successively and uses the denominator of the last coordinate. The strict bounds and their derivations are given at the top of the file. The [log](ordered.txt) records 66,474 ordered pairs. Among 13,076 roots in the required interval, none had a large enough prime-power divisor of the denominator. This second calculation uses the same normalization and a different partition of the exponents.
