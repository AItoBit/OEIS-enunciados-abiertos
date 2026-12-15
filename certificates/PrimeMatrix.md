# A link between A069191 and A228552

This is a conditional implication. Irreducibility of the characteristic
polynomial in A069191 conjecture 1 is an unresolved hypothesis in this argument.

Consider the matrix $M$ with entries $M_{ij}=1$ if $i+j$ is prime,
and $M_{ij}=0$ otherwise, using indices $1,\ldots,n$.
Set $J=\operatorname{diag}((-1)^i)_{1\le i\le n}$ and let $e$ be the
first coordinate vector. Since 2 is the only even prime, the only nonzero
entry for indices of like parity is $M_{11}=1$. Thus
$$
JMJ=-M+2ee^{\mathsf T}.
$$
Let $t_1\ge\cdots\ge t_n$ denote the real eigenvalues of $M$.
The eigenvalues of $JMJ$ are the same, whereas those of $-M$ are
$-t_n,\ldots,-t_1$ in descending order. Adding the positive
rank-one matrix $2ee^{\mathsf T}$ interlaces these two lists. Indeed the
Courant–Fischer maximum of the minimum Rayleigh quotient on an
$i$-dimensional subspace cannot decrease when this matrix is added.
Every $(i+1)$-dimensional subspace meets $e^\perp$ in dimension at least
$i$, where the two Rayleigh quotients agree. This gives
$$
t_i\ge -t_{n+1-i}\ge t_{i+1}\quad(1\le i<n),
\qquad t_n\ge -t_1.
$$

Suppose now that $p(t)=\det(tI-M)$ is irreducible over $\mathbb Q$.
Equality anywhere in the interlacing would give a common root of
$p(t)$ and $(-1)^np(-t)$. Irreducibility forces the first monic
polynomial to divide the second, hence they would be identical by degree.
Their coefficients of $t^{n-1}$ are $-1$ and $1$, respectively, since
$\operatorname{tr} M=1$. This contradiction makes all inequalities strict.

The interlaced list
$t_1,-t_n,t_2,-t_{n-1},\ldots,t_n,-t_1$
is invariant under reversing order and changing signs. Therefore its
first $n$ entries are positive and strictly decreasing. Removing the
alternating signs from those entries gives a permutation of the
eigenvalues of $M$ with exactly the order required by
[OeisA69191.conjecture_2](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/69191.lean).
As a result, conjecture 1 for each $n\ge24$ implies conjecture 2 in
the same range.

It also implies $\det M\ne0$ there. For $16\le n\le23$, direct modular
elimination in `finite_scan.py` (row 225) shows the determinant is nonzero
modulo 1000003. Since a positive integer has integer square root at
least 1, the full conjecture 1 of A069191 implies the full
[A228552 conjecture](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/228552.lean).
The same last deduction works starting with conjecture 2.
