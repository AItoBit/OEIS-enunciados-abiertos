# An omitted odd value in A114137

Row 127 concerns all odd values of the distance from $2^n$ to the next odd semiprime.
The counterexample and period come from [samuelburbulla's contribution](https://github.com/google-deepmind/formal-conjectures/pull/8071).

Set $K=31578183342437226018483364220022071159573$. For every $r$ from 0 to 359,
[verify_114137.py](verify_114137.py) finds integers $a,b>1$ such that
$ab<K$, $ab\mid 2^{360}-1$ and $ab\mid K+2^r$.
The assertions recheck the output by divisibility alone.

Given $n=360q+r$, we have $2^n\equiv 2^r\pmod{ab}$, so
$K+2^n=abc$ for an integer $c>1$. It has at least three prime factors counted with
multiplicity. For each $n$ the set in the infimum is nonempty because $3p$ belongs
to it for any sufficiently large odd prime $p$. Its least element is therefore a
semiprime greater than $2^n$. If the distance were $K$, this least element would
be $K+2^n$, a contradiction. This argument leaves the first question about
infinitely many distances equal to one open.
