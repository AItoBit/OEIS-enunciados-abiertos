# A153330 • The single-orbit bound also suffices for row 144

The four index sets can be obtained from the **individual** estimate
$\rho(t)<4/3$ alone. The key case $v=3$ uses the binary digit sum of
an integer forced by two nearly extremal trajectories. This avoids
any stronger uniform constant or separate estimate for adjacent pairs.

The external input is Theorem 2.23 of Nikzad, Frinkle and Bagherzadeh,
[*On Bounds for Reciprocal Sums and Residues in Collatz Orbits, and Their
Consequences*](https://hexagonmath.org/pdf/2611.00033v1#page=36).
Its proof and the finite records it uses remain external. This note
gives a mathematical implication. The separate Lean file
`CollatzBoth.lean` uses the stronger adjacent-pair input.

The implication for $v=3$ also appears in the
[Lean development associated with draft PR 10156](https://github.com/SatoriYoukai/collatz-step-differences-lean4/blob/21953d1f99163a2fb8eaa0d782f147aff1416a4e/CollatzUnconditional/UpstreamRelaxedReduction.lean).
Its Section 4 uses a trajectory classification and 3-adic divisibility.
Here we obtain the classification directly from the first affine
intercept and use binary digit sums to bound the second intercept.
No priority claim is made.

## Setup

For each terminating $t>0$, write $E(t),O(t)$ for the numbers of
divisions by two and odd operations $x\mapsto3x+1$, respectively, before
the first arrival at 1. Put $H=E+O$. Our only external hypothesis is

$$
\rho(t)=\frac{2^{E(t)}}{3^{O(t)}t}<\frac43.
$$

In fact $\rho(t)\ge1$ since every odd input $x$ multiplies the residue
by $1+1/(3x)$. For a terminating adjacent pair put
$v=H(n+1)-H(n)$ and $q=O(n+1)-O(n)$. Then

$$
\frac34<\frac{2^v}{6^q}
=\frac{n+1}{n}\frac{\rho(n+1)}{\rho(n)}
<\frac43\frac{n+1}{n}.
$$

For $n\ge19$ the upper bound is at most $80/57$. The ratio decreases
by a factor of six at each increase of $q$ by one. The following two
consecutive values straddle the interval for each of $1,6,16$.

| $v$ | $q$ | $2^v/6^q$ | $2^v/6^{q+1}$ |
|---:|---:|---:|---:|
| 1 | 0 | 2 | $1/3$ |
| 6 | 2 | $16/9$ | $8/27$ |
| 16 | 6 | $1024/729$ | $512/2187$ |

Hence these three values of $v$ are excluded. For $v=3$ only $q=1$
can work, giving a ratio of exactly $4/3$. Thus
$\rho(n)=\frac34\frac{n+1}{n}\rho(n+1)<1+1/n$.

## A trajectory of small residue

Suppose now that $v=3$ and $n\ge19$. Set $p=O(n)$ and $E=E(n)$.
Let $h_i$ count the divisions before odd operation $i$, numbered from
$i=0$ to $i=p-1$. Since two odd operations are separated by a division,
$h_i\ge i$ and $h_i-i$ is nondecreasing. Expanding the steps gives

$$
b=2^E-3^p n=\sum_{i=0}^{p-1}3^{p-1-i}2^{h_i}<3^p.
$$

The upper bound follows from $\rho(n)<1+1/n$.
The sum with all $h_i=i$ equals $3^p-2^p$. If $p\ge2$ and
$h_{p-2}>p-2$, the last two terms increase by at least
$3\cdot2^{p-2}+2^{p-1}>2^p$, impossible. Similarly, increasing the
last exponent by two or more adds at least $3\cdot2^{p-1}>2^p$.
Consequently

$$
b=3^p-2^j,\qquad j\in\{p,p-1\},\qquad j\ge0.
$$

For $p=0$ take $j=0$. Each odd operation has a following division even
if it is the last one, so $E\ge p\ge j$. Therefore $t=E-j\ge0$ and

$$
3^p(n+1)=2^j(2^t+1).
$$

Since $3^p$ is odd, $n+1=2^j m$ for a positive integer $m$ satisfying
$3^p m=2^t+1$.

## The second intercept and its binary digits

The first $j$ steps from $n+1$ are divisions. Since $q=1$ and $v=3$,
we have $O(m)=p+1$ and $E(m)=t+2$. Its affine intercept is therefore

$$
2^{t+2}-3^{p+1}m=2^t-3.
$$

This intercept is positive, so $t\ge2$. Let $w(z)$ count ones in the
binary expansion of a natural number. Carries cannot increase the total
number of ones, and multiplication by a power of two preserves it.
The intercept formula applied to $m$ now gives

$$
t-1=w(2^t-3)\le\sum_{i=0}^p w(3^i)\le\sum_{i=0}^p(2i+1)=(p+1)^2.
$$

The last inequality follows from $3^i\le 2^{2i}$.
If $p\ge1$, the divisibility $3^p\mid 2^t+1$ forces $t$ odd and
$3^{p-1}\mid t$. Indeed, for odd $r$ coprime to 3, the alternating
quotient $(2^r+1)/3$ is nonzero modulo 3 since it is congruent to
$r$. Each tripling of the exponent increases the 3-adic valuation by
one because $x^2-x+1$ is congruent to 3 modulo 9 when $x\equiv-1$
modulo 3.

For $p\ge4$ this is impossible, since $3^{p-1}>(p+1)^2+1$ at $p=4$
and thereafter by induction. The remaining cases use
$(w(1),w(3),w(9),w(27))=(1,2,2,4)$.

* If $p=0$ then $t\le2$ and $n=2^t\le4$.
* If $p=1$ then $t\le4$ is odd, hence $m\le3$ and $n\le5$.
* If $p=2$ then $t\le6$ is an odd multiple of 3, so $t=3$,
  $m=1$ and $n\le3$.
* If $p=3$ then $t\le10$ is a multiple of 9, so $t=9$ and $m=19$.
  But the trajectory from 19 has at least five odd inputs before
  reaching 1. Its first five are $19,29,11,17,13$, contradicting
  $O(m)=4$.

Thus $v=3$ is excluded for $n\ge19$ as well.

## Initial values

For $1\le n\le18$, direct iteration gives

$$
1,6,-5,3,3,8,-13,16,-13,8,-5,0,8,0,-13,8,8,0.
$$

The desired index sets are exactly $\{1\},\{2\},\{8\},\{4,5\}$
for $1,6,16,3$ respectively. All reasoning concerns pairs with
a defined stopping-time difference, as required by the original statement.
