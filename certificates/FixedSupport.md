# A245211 with a fixed number of distinct prime factors

[OEIS A245211](https://github.com/oeis/oeisdata/blob/main/seq/A245/A245211.seq) · [Statement 323](../snapshot/FormalConjectures/OEIS/245211.lean#L66) asks whether
$21$ is the only positive integer $n$ equal to the sum of $d\tau(d)$ over its
proper positive divisors. Here $\tau$ counts divisors. The argument below
allows arbitrary multiplicities.

* For any fixed $r\ge 1$ there is an explicit finite search for all fixed points
  with $r$ distinct prime divisors. It does not bound $r$ itself.
* For at most two prime divisors, the only fixed point is 21. A sharper estimate
  reduces this case to 529 ordered exponent pairs. The independent [integer check](two_support.py)
  and its [results](two_support.txt) cross-check the direct proof below.

These are written arguments with a separate exact computation. The
[squarefree results](squarefree_cycles.md) address a different range.

## A rational approximation with a positive remainder

Suppose $n=\prod_{i=1}^{r}p_i^{e_i}$ with $e_i\ge1$, and put $T=\tau(n)=\prod_i(e_i+1)$.
Define
$$
F_e(p)=\sum_{j=0}^e(j+1)p^j,\qquad
h_e(p)=F_e(p)/p^e=e+1+\frac{e}{p-1}-\frac{1}{(p-1)^2}
                         +\frac{1}{p^e(p-1)^2}.
$$
The last identity follows by multiplying by $(p-1)^2$.
Adding the term $n\tau(n)$ and using multiplicativity gives the equivalent equation
$$
\prod_i h_{e_i}(p_i)=T+1.
$$
The number 1 is not fixed, and a prime power cannot work since $F_e(p)\equiv1\pmod p$.
For $r\ge2$, the contribution from $n/p_i$ is strictly less than $n$. Thus
$$
p_i> A_i:=\frac{T e_i}{e_i+1}\ge T/2\ge\sqrt{T}.
$$

## Effective finiteness for every fixed support size

For each prime power introduce two denominators $d=p_i-1$ and $d'=p_i^{e_i}$
with weights 2 and 1, respectively. Sort the $2r$ denominators increasingly,
breaking ties arbitrarily. Each $d$ precedes its own $d'$. Starting at $T$,
approximate the product one denominator at a time. At $d$ change the local
factor from $e_i+1$ to $e_i+1+e_i/d-1/d^2$. At $d'$ add $1/(d'd^2)$.
Every change is strictly positive because $p_i\ge3$.

Let $D$ be the product of the denominators already processed, each raised to
its weight. The current approximation has denominator dividing $D$. If $x$
is the next denominator, the gap to $T+1$ is positive and at least $1/D$.
For every factor, the fraction of its exact value still missing is at most
$1/x$. Before its first update the missing amount is less than $e_i/(p_i-1)$,
and after the first update it is at most $1/p_i^{e_i}$. The relative gap of
the product is at most the sum of these fractions, by
$1-\prod_i(1-u_i)\le\sum_i u_i$ for $0\le u_i\le1$. Therefore
$$
1/D\le (T+1)r/x,\qquad x\le B D,\qquad B=r(T+1).
$$
When processing $x$ with weight $w$, the quantity $BD$ increases to
$BDx^w\le(BD)^{w+1}$. Starting from $B$, it follows that the last
denominator is bounded by $B^{6^r/2}$, since the last weight is 1 and
the product of all $w+1$ is $6^r$. This bounds every prime power.
As $2r\le2^r\le T$, we have $B<T^2$. Consequently
$$
T^{e_i/2}<p_i^{e_i}<T^{6^r},\qquad e_i<2\cdot6^r.
$$
First enumerate the finite exponent vectors, then apply the bound using
their actual $T$. This also gives an explicit bound solely in terms of $r$,
since $T\le(2\cdot6^r)^r$. It is very large.

## Bounds for two prime divisors

Write $n=p^a q^b$ with $p<q$. Set $h=h_a(p)$, $k=h_b(q)$, so $hk=T+1$.
From $h_e(s)<(e+1)(1+1/(s-1))$ we get
$$
1<T\left(\frac2{p-1}+\frac1{(p-1)^2}\right)\le\frac{3T}{p-1},
\qquad p\le3T.
$$
Since $p-1\ge a(b+1)$, the unfilled gap after taking the first exact factor satisfies
$$
T+1-(b+1)h=1-\frac{a(b+1)}{p-1}
        +\frac{(b+1)(1-p^{-a})}{(p-1)^2}\ge \frac1{p^2}.
$$
But the same gap is $h(k-b-1)<hb/(q-1)<2T/(q-1)$.
In particular $q-1<2Tp^2\le18T^3$.

Now delete the two positive remainders in the closed form, writing
$h_0=h-1/[p^a(p-1)^2]$ and $k_0=k-1/[q^b(q-1)^2]$.
The product $h_0 k_0<T+1$ has denominator dividing $(p-1)^2(q-1)^2$.
Expanding the difference and dropping the negative cross term gives
$$
1\le (q-1)^2 k/p^a+(p-1)^2 h/q^b.
$$
Since $p\nmid F_a(p)$, we have $p^a\mid F_b(q)$, and likewise $q^b\mid F_a(p)$.
Thus $p^a/q^b\le k$ and $q^b/p^a\le h$. Multiplying the last displayed inequality
separately by $p^a$ and $q^b$ and using $hk=T+1$ gives
$$
\max(p^a,q^b)\le2(T+1)(q-1)^2<648(T+1)T^6<T^{12}.
$$
The last inequality uses $T\ge4$. Since both primes exceed $\sqrt T$,
both exponents are at most 23.

The program loops over $1\le a,b\le23$ and primes $a(b+1)<p\le3T$.
It searches $\max(p+1,b(a+1)+1)\le q\le1+2Tp^2$ by integer comparisons.
For fixed $p,a,b$, $F_b(q)/q^b$ is strictly decreasing in $q$, being a
constant plus positive inverse powers. Therefore no root can be missed.
The only root with both bases prime is $p=3,q=7,a=b=1$.
Indeed $1+2\cdot3+2\cdot7=21$.

## A proof for two prime divisors without enumeration

We retain $p<q$, the notation above and the inequalities
$$
p-1\ge a(b+1),\qquad p^a\le k(q-1)^2+(T+1)(p-1)^2.
$$
Since $h<(a+1)p/(p-1)\le p$ and $q^b\mid F_a(p)<p^{a+1}$, we have $b\le a$.
Set
$$
G=T+1-(b+1)h=h(k-b-1)>0.
$$
Then $b/q\le G/h<b/(q-1)$ by summing the inverse powers of $q$.
It follows that $q=\lceil bh/G\rceil$.

### Excluding large exponents

Suppose $a\ge5$. Since $b+1\le (p-1)/5$, we have
$T+1\le p+(b+1)<6p/5$ and $k<3(b+1)/2<3p/10$.

If $p-1>a(b+1)$, the displayed formula for $G$ above gives $G>1/(p-1)$.
Hence
$$
q-1<bh(p-1)<(T+1)p<6p^2/5.
$$
Consequently $k(q-1)^2<(54/125)p^5<p^5/2$ and
$(T+1)(p-1)^2<2p^3<p^5/2$. Since $p\ge11$, the combined bound divided by $p^5$ is at most $54/125+2/121=6784/15125<1/2$. This contradicts $p^a\ge p^5$.

If $p-1=a(b+1)$, then $G=(b+1)(1-p^{-a})/(p-1)^2$. Substitution gives
$$
bh/G=C+\frac{C}{p^a-1}-\frac{b}{b+1},\qquad C=a^2 b(T+1).
$$
Here $a^2(b+1)(T+1)=a(p-1)(T+1)<p^3-1\le p^a-1$ since
$a\le(p-1)/2$ and $T+1<2p$. Thus $C-1<bh/G<C$, forcing the prime $q$
to equal the composite $C$. Both cases are impossible, proving $b\le a\le4$.

### Small exponents

Both primes are odd. For odd $x$, $F_e(x)$ is odd precisely when
$e\equiv0,1\pmod4$, since its parity is that of $(e+1)(e+2)/2$.
If either exponent is odd, $T+1$ is odd, leaving $(a,b)=(1,1)$ or $(4,1)$.
If both exponents are even, $(4,4)$ fails by parity. Also
$F_2(x)=1+2x+3x^2\equiv2\pmod4$ for odd $x$.
For $(2,2)$ the product $F_a(p)F_b(q)$ has 2-adic valuation 2, whereas
$T+1=10$ has valuation 1. For $(4,2)$ these valuations are 1 and 4.

It remains to consider $b=1$. Put $D=(T+1)p^a-2F_a(p)=p^aG$.
The equation now reads $qD=F_a(p)$, so $D$ divides $(T+1)p^a$.
As $D\equiv-2\pmod p$, this gives $D\mid T+1$.
For $a=4$ the lower bound on $G$ gives
$D\ge2(p^4-1)/(p-1)^2>2p^2>11=T+1$, a contradiction.
For $a=1$, $D=p-2$ divides 5, so $p=3$ or $7$.
Only $p=3,q=7$ has $p<q$, completing the argument.

## Related work and scope

M. A. Sugui, [Formal Verification of Parity Obstructions and Fixed-Point Exclusions for Proper-Divisor Moments](https://doi.org/10.5281/zenodo.24372700), reports parity, dominance and prime-power obstructions, and classifications for small numbers of factors counted with multiplicity. We used the abstract for context and did not verify that separate Lean project. This note bounds the number of **distinct** prime divisors while allowing repeated factors of arbitrary exponent. All estimates used here are derived above. No priority claim is intended.
