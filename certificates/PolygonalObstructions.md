# A fixed-divisor criterion for the polygonal prime sums in A228425

This establishes the local arithmetic conditions in conjectures 3 and 4 of
[OEIS A228425](https://oeis.org/A228425). It does not show that an admissible
sum takes a prime value for each sufficiently large total.

For integers $k,m>2$, put $A=k-2$, $B=m-2$ and let
$$
f_n(x)=P_k(x)+P_m(n-x)
=n+A\binom{x}{2}+B\binom{n-x}{2},
\qquad 1\le x<n.
$$
Write $d_n$ for the gcd of these values. A prime dividing all of them is a
fixed prime divisor for this $n$.

## Exact gcd for opposite parities

If $k$ and $m$ have opposite parity, then for every $n\ge4$,
$$
d_n=\gcd(f_n(1),f_n(2),f_n(3))=\gcd(n,A,B).
$$

To see this, write $d=\gcd(f_n(1),f_n(2),f_n(3))$. Direct differences give
$$
f_n(2)-f_n(1)=A-B(n-2),\qquad f_n(3)-2f_n(2)+f_n(1)=A+B.
$$
Thus $d$ divides $A+B$ and $B(n-1)$. The first is odd. Using
$$
2B f_n(1)-B(n-1)(2+B(n-2))=2B
$$
shows that $d$ divides $2B$, and oddness gives $d\mid B$.
It follows that $d\mid A$, and then $d\mid n$ by the formula for $f_n(1)$.
Conversely $\gcd(n,A,B)$ divides every $f_n(x)$, proving both equalities.

## Necessary conditions for eventual prime values

Consequently $d_n=1$ for every sufficiently large $n$ **if and only if**
the two orders have opposite parity and $\gcd(k-2,m-2)=1$.

Indeed, in the opposite-parity case a common prime divisor of $A$ and $B$
divides all the values whenever $n$ is a multiple of that prime. If the
orders are both even, every value is even for even $n$. If both are odd,
$P_k(x)$ and $P_m(x)$ are congruent modulo 2 to $x(x+1)/2$.
The pattern $0,1,1,0$ for $x=0,1,2,3$ modulo 4 is symmetric under
$x\mapsto3-x$, so all values are even for $n\equiv3\pmod4$.
In each obstructed progression, all the values are at least $n$ and hence
are composite once $n$ exceeds the fixed prime.

For $k=3,4,6$, the numbers $k-2$ are $1,2,4$, so opposite parity suffices
to eliminate every fixed prime divisor. For $k=5$ the criterion becomes
$m$ even and $m\not\equiv2\pmod3$, exactly $m\equiv0,4\pmod6$.
These are precisely the classes singled out in conjectures 3 and 4.

A gcd of one cannot settle the existence of a prime. For instance, for
$(k,m)=(3,22)$ and $n=39$, the gcd is one yet all 38 values are composite,
as checked in `polygonal_pairs.py`.
