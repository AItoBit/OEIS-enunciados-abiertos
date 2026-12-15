# A153330 • Two consequences of a bound on adjacent Collatz residues

This note concerns rows 144 and 145. The argument uses Corollary 3.13
and Theorem 3.15 of Behzad Nikzad, Karl Frinkle and Fatemeh Bagherzadeh,
[*On Bounds for Reciprocal Sums and Residues in Collatz Orbits, and Their
Consequences*](https://hexagonmath.org/2611.00033v1), preprint, 3 November
2026, [PDF, p. 48](https://hexagonmath.org/pdf/2611.00033v1#page=48).
The accompanying Lean proofs take the integer version of this estimate
as an explicit hypothesis. Its full proof has not been verified here.
The separate [draft PR 10156](https://github.com/google-deepmind/formal-conjectures/pull/10156)
also addresses row 144. The deductions below do not require its code.

## Conventions and external input

Suppose $n>0$ and $a(n)=\operatorname{some}(v)$. By definition both
$n$ and $n+1$ reach 1. Count divisions by two as $E(t)$ and operations
$x\mapsto3x+1$ as $O(t)$ up to the **first** arrival at 1.
The height in the original file is $H(t)=E(t)+O(t)$. In the shortcut
description used by the paper, each odd operation includes its following
halving, so it contributes one to **each** count. Thus
$v=H(n+1)-H(n)$. No universal convergence is needed.

Put $q=O(n+1)-O(n)$ and $\rho(t)=2^{E(t)}/(t3^{O(t)})$. Direct substitution gives

$$
\frac{2^v}{6^q}=\frac{n+1}{n}\frac{\rho(n+1)}{\rho(n)}=\frac1{W(n)}.
$$

The cited results give $3/4<W(n)<4/3$ outside
$S=\{1,2,4,5,8\}$. This interval is invariant under reciprocation.
For $v\ge0$ one has $q\ge0$, since $q<0$ would force $2^v/6^q\ge6$.
For $v<0$ apply the same reasoning to $-v,-q$. Consequently, for
$k=|v|$ and $d=|q|$,

$$
3\cdot6^d<4\cdot2^k,\qquad 3\cdot2^k<4\cdot6^d.
$$

The Lean hypothesis `OeisA153330.Paper.AdjacentBound` asks only for the
existence of such a natural $d$ for each nonexceptional terminating pair.

## Finite deduction

If $k<28$, then $d\le10$ since $3\cdot6^{11}>4\cdot2^{27}$.
Testing the two integer inequalities over these 308 pairs gives the
complete list below, with witnesses for $k=5x+8y$.

| $d$ | $k$ | $x$ | $y$ |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 2 | 5 | 1 | 0 |
| 3 | 8 | 0 | 1 |
| 4 | 10 | 2 | 0 |
| 5 | 13 | 1 | 1 |
| 7 | 18 | 2 | 1 |
| 8 | 21 | 1 | 2 |
| 9 | 23 | 3 | 1 |
| 10 | 26 | 2 | 2 |

The numbers $28,29,30,31,32$ have representations with $(x,y)$ equal to
$(4,1),(1,3),(6,0),(3,2),(0,4)$ respectively. Adding 5 preserves
representability, which proves it for all $k\ge28$.

Thus no magnitude in $\{1,3,6,16\}$ is possible outside $S$.
Direct first-arrival counts give

$$
(a(1),a(2),a(4),a(5),a(8))=(1,6,3,3,16)
$$

with the option wrappers omitted. This proves the claimed index sets
in row 144. Of these five positions only $a(8)=16=5\cdot0+8\cdot2$
survives the exclusions in row 145, so that conclusion follows as well.

## Checks and remaining dependencies

The accompanying script `check_collatz_gaps.py` reproduces the table
and the exceptional pairs from exact integer or rational arithmetic.
It also checks several numerical ingredients of the cited preprint.

* It independently evaluates the rounded counting sum in equation (164)
  by counting parity strings in a sparse array indexed by the rounded
  value in eighths and the odd count capped at 38. The sum is below
  $3/32$. The first 30 decimal places agree with the preprint.
* The low-height comparison needs only $M=2^{20}$ here. We verify
  $\rho(t)\le\rho(993)$ directly for $1\le t<M$ by following each
  trajectory until it first falls below $t$, then appending previously
  established counts. This replaces the larger cutoff in equation (35).
* With this $M$ one still has $(9/50+2456/M)/3<61/1000$. If one accepts
  the preprint's high-orbit estimate (Lemma 2.20) and its cited finite
  height record (34), split a terminating trajectory at its first
  state at most $D=28019077177231758495$ and then at its first state
  below $M$ thereafter. The sum of odd-input reciprocals in the first
  part is below $9/50$. In the second it is at most $2456/M$.
  Each odd input $x$ contributes a factor $1+1/(3x)$ to $\rho$.
  Since $\log(1+u)\le u$, this gives
  $1\le\rho(t)<\rho(993)\exp(61/1000)<1.331964$.
  The final comparison follows by bounding the exponential series after
  degree two by a geometric tail as in (165), checked exactly in the script.
* These bounds imply the strict adjacent interval for $n\ge973$ by
  $1.331964\cdot974/973<4/3$. The script also checks every pair with
  $1\le n<39999$, the full finite range used in the paper.

The large finite height record in (34), attributed to Eric Roosendaal,
and the analytic proof of the high-orbit estimate remain external.
The finite checks do not certify either of them. The Lean results are
conditional reductions and make no claim to a complete formal proof
of the preprint.

## The third statement from the individual bound

For a terminating orbit starting at $n$, put $s=E+O$ and let $d=O$ be
its number of odd steps. The individual estimate and the elementary lower
bound amount to $n6^d\le2^s$ and $3\cdot2^s<4n6^d$.
Use $t,e$ for the second member of a terminating pair. At $n\ge8$ these
inequalities imply
$$
3/4 < 2^{t-s}6^{d-e} < (4/3)(n+1)/n \le 3/2.
$$
After cancelling the common powers, if $|t-s|<28$ then $|d-e|\le10$
because $6^{11}>2\cdot 2^{27}$. Enumerate the signed exponent differences
in this band, omitting $t-s=1,3,6$ as in the statement. Each remaining
$z=|t-s|$ has $z=5x+8y$ with $y=2z\bmod 5$ and $x=(z-8y)/5$.
For $z\ge28$ the induction above applies. The seven smaller starting
points have differences $1,6,-5,3,3,8,-13$, so their eligible magnitudes
are also representable. This argument uses only an individual estimate,
even when the exponents $d,e$ are supplied existentially. The
[argument for the second statement](CollatzSingle.md) needs the actual odd-step counts.
