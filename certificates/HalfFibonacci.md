# A120424 • A quantitative restriction on unit gaps

This note treats rows 137 and 138 for the original initial values 1 and 3.
[Issue 8209](https://github.com/google-deepmind/formal-conjectures/issues/8209)
and [PR 8210](https://github.com/google-deepmind/formal-conjectures/pull/8210)
record an earlier incompatibility result by the OEIS Open project.
The argument below gives an explicit lower bound on oscillation and a
sublinear bound on the number of unit gaps. It leaves both conjectures
individually unresolved. No priority claim is made.

Let $E(N)$ denote the proportion of even terms among $a_0,\ldots,a_{N-1}$.
Write $H(N)$ for the number of $n<N$ with $|a_{n+1}-a_n|=1$. Put

$$
\lambda=\frac{11+\sqrt{105}}8,\qquad c=\tfrac12\log_2\lambda
=0.70459\ldots,\qquad \mu=\frac{5+\sqrt{33}}4.
$$

**Results.** We have $H(N)=O(\sqrt N)$. Infinitely many unit gaps occur
if and only if infinitely many terms are powers of two. If this happens,
then with $\alpha=\liminf E(N)$ and $\beta=\limsup E(N)$,

$$
\beta\ \ge\ \max\left\{
1-\frac{1-\alpha}{1+c(1-\alpha)},\,
1-\frac{2}{3+\log_2\mu}\right\}>0.54807.
$$

In particular, convergence of $E(N)$ to **any** value below 1 would imply
finitely many unit gaps. The last bound also works without assuming convergence.

## Blocks of the recurrence

Let $g_n=f(a_n)$, where $f$ halves an even argument and leaves an odd one fixed.
Then $a_{n+2}=g_n+g_{n+1}$ and $g_{n+2}=f(g_n+g_{n+1})$.
Start at $r_0=2$, with $u_0=g_1=3$ odd and $e_0=g_2=2$ even.
At an index $r_j$ put $u_j=g_{r_j-1}$ and $e_j=g_{r_j}$, and write
$k_j=\nu_2(e_j)\ge1$.

From the pair $(u,e)=(u_j,e_j)$ the next two terms of $g$ are $u+e,u+2e$,
both odd and separated by $e$. As long as the gap is even the next term
is the average of the pair. Each averaging step multiplies the signed gap
by $-1/2$. Exactly $k_j$ such steps bring the gap to an odd value
$\delta=e(-1/2)^{k_j}$. Until that final step both entries are odd,
and on the last step only the second becomes even. Thus the next even
index of $g$ is $r_{j+1}=r_j+2+k_j$. Averaging preserves the first entry
plus twice the second. Solving with the final signed gap gives

$$
u_{j+1}=u_j+\frac{5e_j-2\delta}3,\qquad
e_{j+1}=u_j+\frac{5e_j+\delta}3.
$$

These positive pairs show inductively that the blocks cover the whole tail.

The odd terms of $a$ after index 2 occur exactly at $r_j+1,r_j+2$.
For $n\ge3$, if $a_n$ is odd then $a_{n+1}-a_n=g_{n-1}\ge2$,
since every $g_i$ with $i\ge1$ is at least 2 by induction.
If $a_n$ is even then $a_{n+1}-a_n=g_{n-1}-g_n$.
For an absolute difference of 1 in the latter case, the two terms of $g$
must be of opposite parity. Since $a_n=g_{n-2}+g_{n-1}$ is even and
two successive $g$ terms cannot both be even, $g_{n-1}$ is odd, so $n$
must be an even-term index $r_{j+1}$. The absolute difference there equals
$|\delta|=e_j/2^{k_j}$, equal to 1 precisely when $e_j=2^{k_j}$.
Equivalently, $a_{r_j}=2^{k_j+1}$. All powers of two at least 4 arise at
indices with even-valued $g$, and $a_n>2$ for $n\ge1$.
This proves the equivalence and the index shift.

## Growth and spacing

Set $W_j=u_j+(\lambda-1)e_j$. Since $s=\delta/e_j\in[-1/2,1/4]$,
the block identities give

$$
W_{j+1}=\lambda u_j+\frac{5\lambda+(\lambda-3)s}{3}e_j
\ge \lambda W_j.
$$

Indeed $\lambda<3$ and $(5\lambda+(\lambda-3)/4)/3=\lambda(\lambda-1)$.
Also $u_j\le 2e_j$ for all $j$, directly from the formulas and the initial pair.
Hence $e_j\ge W_0\lambda^j/(\lambda+1)>\lambda^j$.

Whenever block $j$ produces a unit gap, $k_j=\log_2 e_j>2cj$.
Two successive blocks cannot both do so, because
$2< e_{j+1}/e_j <4$. In fact $u_j/e_j\in[6/7,2]$ by the formulas
and $3/2\le (5+s)/3\le7/4$.
If $h$ such blocks finish before $N$, their indices start no earlier
than $0,2,4,\ldots,2(h-1)$, respectively. Their disjoint lengths sum to
at least $2c h(h-1)$, so $2c h(h-1)\le N$. The two initial unit gaps
at 1 and 2 give $H(N)\le h+2$.

## Density

Because each block has two odd terms of $a$ and length at least three,
$\alpha\ge1/3$. For $N_j=r_j+3$ and $M_j=r_{j+1}+1=N_j+k_j$,
both prefixes contain exactly $2j+4$ odd terms. Consequently

$$
\frac{1}{1-E(M_j)}-\frac{1}{1-E(N_j)}
=\frac{k_j}{2j+4}.
$$

Along infinitely many blocks producing unit gaps the right-hand side has
lower limit at least $c$. If $\beta<1$, applying the increasing continuous
function $x\mapsto1/(1-x)$ gives $1/(1-\beta)\ge1/(1-\alpha)+c$.
Rearranging gives the stated bound. When $\beta=1$ the bound is immediate.

## A stronger bound independent of the lower limit

To sharpen the second bound, retain the lengths of earlier blocks.
Use $V_j=u_j+(\mu-1)e_j$. At $k_j=1$ the transition has $s=-1/2$,
so $V_{j+1}=\mu V_j$ by $2\mu^2-5\mu-1=0$.
At $k_j\ge2$ we have $e_{j+1}>2e_j$ and $u_j\le2e_j$ gives
$u_{j+1}\ge u_j+3e_j/2\ge7u_j/4>(\mu/2)u_j$.
Thus for all $k_j$,

$$
V_{j+1}\ge 2^{1-k_j}\mu V_j.
$$

Since $V_0>\mu+1$ and $V_j\le(\mu+1)e_j$, multiplication yields
$\log_2 e_j>j(1+\log_2\mu)-\sum_{i<j}k_i$.
Whenever block $j$ produces a unit difference, $k_j=\log_2 e_j$.
Hence $M_j=5+2j+\sum_{i\le j}k_i>5+j(3+\log_2\mu)$.
The odd count at $M_j$ is $2j+4$. Taking the upper limit along
infinitely many such blocks gives $\beta\ge1-2/(3+\log_2\mu)$.

For the decimal comparison, $\mu>268614/100000$ by squaring and
$268614^{2000}>2^{2851}100000^{2000}$, so
$1-2/(3+\log_2\mu)>1-2/(3+2851/2000)>0.54807$.
The accompanying script certifies these comparisons using integers.
