# Written arguments for selected OEIS declarations

These notes use the Lean definitions in the supplied archive. The arguments below are mathematical or computational. I have not kernel-checked them in Lean. The links identify related prior work and prevent attributing existing results to this project.

## A251758, row 330

[Source](https://oeis.org/A251758) · [Related proof PR #8297](https://github.com/google-deepmind/formal-conjectures/pull/8297)

Let $1=d_0<\cdots<d_r=n$ be the divisors of $n\ge2$. By reversing the divisors via $d_i d_{r-i}=n$, the reciprocal of the unfloored quotient is
$$F(n)=\sum_{i=1}^{r}\frac1{d_{i-1}d_i}.$$
Thus $a(n)=8$ means $1/9<F(n)\le1/8$. The first term forces $d_1\ge11$, since it is prime. Put $q_1,\ldots,q_8=11,13,17,19,23,29,31,37$ and $q_0=1$.

If the number of distinct prime factors is $t\le 8$, replacing the $i$-th smallest prime factor by $q_i$ and preserving its exponent can only increase $F$. Indeed the corresponding bijection on divisors decreases each divisor weakly, so it decreases every order statistic weakly. For the resulting integer, the divisors start with $1,q_1,\ldots,q_t$, and every subsequent divisor is a composite at least 121. Write
$$L_t=\sum_{i=1}^t(q_{i-1}q_i)^{-1},\quad
U_t=L_t+(121q_t)^{-1}+\prod_{i=1}^t(1-q_i^{-2})^{-1}-1-\sum_{i=1}^t q_i^{-2}.$$
The first transition to a composite adds at most $1/(121q_t)$. Every later term is at most the reciprocal square of its smaller divisor, so the geometric product over all composites supported on these primes gives the stated upper bound.

Direct rational arithmetic in [check_large.py](check_large.py) gives $U_t<1/9$ for every $1\le t\le7$, and $1/9<L_8<U_8<1/8$. Therefore at least eight primes are necessary. Their least possible product is $35336848261$, which itself has $L_8\le F\le U_8$. This proves minimality and attainment.

## A261876, row 343

[Source](https://oeis.org/A261876) · [Related refutation PR #8070](https://github.com/google-deepmind/formal-conjectures/pull/8070)

The quantified statement fails. For each fixed $n$, form lists $D_s$ of all ordered nonnegative pairs $(x,y)$ with $x^2+y^2=s\le n$. Every ordered quadruple occurs exactly once in the disjoint union of $D_s\times D_{n-s}$ over $s$. For each tuple test whether $v=xy(c_1x^2+c_2y^2+c_3z^2)$ satisfies $\lfloor\sqrt v\rfloor^2=v$ using integer arithmetic.

| Coefficients | n | Ordered quadruples | Square hits |
| --- | ---: | ---: | ---: |
| (42,98,14) | 56271 | 37516 | 0 |
| (42,98,14) | 80519 | 40848 | 0 |
| (42,98,14) | 867711 | 656320 | 0 |
| (18,38,18) | 822335 | 496920 | 0 |

All coefficients belong to the Lean set. Reproduce with [verify_261876.py](verify_261876.py). As a cross-check, $n\equiv7\pmod8$ forces all four coordinates nonzero. Jacobi's four-square formula then gives exactly $8\sigma(n)/16=\sigma(n)/2$ ordered nonnegative quadruples, as verified in the script. One failed pair of parameters suffices, with no assertion of minimality or novelty.

## A331631, row 368

[Source](https://oeis.org/A331631) · [Related PR #8625](https://github.com/google-deepmind/formal-conjectures/pull/8625) · [Related PR #9282](https://github.com/google-deepmind/formal-conjectures/pull/9282)

For a positive seed $s$ with $d$ decimal digits, Euler's theorem gives $3^{\varphi(10^d)}\equiv1\pmod{10^d}$. The final $d$ decimal digits of $s3^{\varphi(10^d)}$ therefore equal $s$. In Lean's least-significant-first representation, those digits are a prefix, which is an infix. Hence the least positive stopping exponent exists.

Start with the empty history. At each stage append the block $s,3s,\ldots,3^e s$ for the least unused positive $s$ and its first stopping exponent $e$. The old set of used values is closed under division by 3 whenever exact. This holds initially and is preserved because the predecessor of a noninitial block term is in the block, and $s/3$ when integral is smaller than the least missing value. Consequently no member $3^j s$ was previously used, since closure would give $s$ itself. Within each block the terms increase strictly.

The cumulative lengths start at zero and grow by $e+1$ at every step. They tend to infinity and witness the required consecutive boundaries. The resulting infinite sequence is injective and contains every positive integer since the least missing value increases strictly after each block.

## A280864, row 364, partial

[Source and prior results](https://oeis.org/A280864)

At each step let $R$ be the product of required primes. A fresh prime $p$ gives an unused eligible candidate $Rp$, so the greedy sequence exists. Infinitely many primes appear, since otherwise a fixed fresh prime times the product of all appearing primes gives a uniform bound on the terms, contradicting unusedness.

At the first appearance of a prime $p>2$ the selected value equals $Rp$ by divisibility and greediness. If $R>1$, the next term is $p$ because it alone is required and has never been used. Immediately afterwards only $p$ is forbidden and nothing is required. If this case occurs at arbitrarily large primes, every fixed permanently missing positive value is eligible at infinitely many such times, contradicting injectivity and greediness.

If $R=1$, the next term is $2p$, then only 2 is required and only $p$ forbidden. This gives coverage of all even values when this case occurs infinitely often. The unproved step is coverage of odd composites if all sufficiently large fresh primes first appear alone.

## Reproducing the finite checks

Run the following from the directory containing these scripts. Python 3.10+ suffices.

```sh
python3 check_large.py
python3 verify_261876.py
c++ -std=c++17 -O3 square_search.cpp -o check
./check
```

The square search only needs $8k+7$ for A261876(1) and A280831. Legendre's three-square theorem handles numbers outside $4^a(8k+7)$ by setting $y=0$ and, for A261876, assigning a nonzero coordinate to $z$. Doubling all coordinates preserves each square predicate by multiplying its radicand by 16. The finite searches leave unrestricted input sizes unresolved.

## An infinite family of failures for the revised four-square question

[Sun, arXiv:1604.06723v14](https://arxiv.org/pdf/1604.06723v14), Definition 1.1 and Conjecture 4.13(iv), keeps $(18,38,18)$ in its list. This distinguishes the $822335$ test above from the $(42,98,14)$ instance, which is absent from that revision.

For every nonnegative $k$, the same $(18,38,18)$ assertion fails at $4^k\cdot822335$. Indeed, if four squares sum to a multiple of 4, their residues show that all coordinates are even or all are odd. In the odd case $xy(18x^2+38y^2+18z^2)$ is 2 modulo 4, impossible for a square. Thus all four coordinates are even. Halving them divides the sum by 4 and the radicand by 16, preserving squareness because a square divisible by 16 has root divisible by 4. Descending $k$ times contradicts the exhaustive base computation. Conversely every representation lifts by doubling all coordinates.

## A237348, rows 293 and 294, a necessary quantitative bound

Fix $d$ and let $p_i$ denote the one-based $i$-th prime. Suppose every integer in $(N,X]$ admits the required split $k+m$. Define $A=\{1\le i\le p_X:p_i+2d\text{ is prime}\}$ for $X>0$. Each split yields $(k,p_m)\in A\times A$ because $k\le X\le p_X$ and $p_m\le p_X$. The sum $k+m$ can be recovered as $k+\pi(p_m)$, so there are at most $|A|^2$ possible sums. Hence $X-N\le|A|^2$. At $d=1$, eventual coverage forces infinitely many twin primes.

## Independent enumeration for row 343

The [second verifier](crosscheck_261876.cpp) loops over $a\le b\le c$ under
$4a^2\le n$, $3b^2\le n-a^2$, $2c^2\le n-a^2-b^2$. A table of exact
squares supplies $d\ge c$ whenever $n-a^2-b^2-c^2=d^2$. Starting from each
sorted tuple, lexicographic permutation enumerates each distinct ordering once,
including when coordinates coincide. Integer comparisons correct the initial
floating-point estimate of the square root before any decision is made.

For $822335$ there are 20,786 sorted tuples. Their 496,920 orderings give zero
hits, as in the sum-of-two-squares enumeration. See [both counts for each
case](../verification/four-squares.txt). The [Lean descent](../Proofs/FourSquareDescent.lean)
takes failure at the base as a hypothesis. The computational proof of this
base case is separate from the Lean proof of propagation.
