---
name: theory/g0_cycles/L15391_cycle_denominators_from_short_sums/evidence
desc: |
  Compare matrix rank with polynomial division and check the
  finite denominator bounds for both shifts on signed laps,
  including primitive words of ranks two and three.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15391_cycle_denominators_from_short_sums/evidence

[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_index|..]]

[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15391_cycle_denominators_from_short_sums/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15391_cycle_denominators_from_short_sums/evidence/main.py --quick
~~~

Allow a few seconds. The checker uses the shared tools package and
Python integers and fractions. It needs no input files.

## Exact arithmetic

The program starts with cumulative gap sums, a phase lift, piece
ends and periods, and a dimension $N$. It computes the denominator
$Q$ from the closing numerator. Successive forward differences
give the short sum. The checker locates its support relative to
the cuts and compares its modular value with the closing numerator
times the predicted multiplier.

For each surviving position $v$, round $Nj(v)/p$ to the nearest
integer, breaking ties upward. The time error is at most
$p/(2N)$. In the notation of the
[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_proof|proof]],
this tests the localization bound with $A=4$. The code scales by
$6^{\lceil p/N\rceil+3g+4}$ and keeps the endpoint power $x^N$
until polynomial division.

The checker computes $F_0$ by a polynomial gcd with
$3^p x^N-2^S$, normalizes to primitive integer coefficients, and
divides out $F_0$ to obtain $F_1$. Independently it reduces products
in the ordinary monomial basis and changes to the scaled basis.
It checks integrality and computes the rank $t$ by integer
elimination. It requires
$t=\deg F_1$, $N\mid gt$, and the predicted leading and constant
coefficients for both factors. Some small examples have
$Q\le2^{gw}$. The test for positive rank uses the sufficient
size hypothesis only where it holds.

To check the maximum absolute row sum, the program raises it
to the power $N$ and compares it with the integer
$$
2^{NB_*}=\min(p,mw)^N\,2^{5p+N(12R+19)}.
$$
The same power clears fractions in the exponents in (6) and (7).
The code checks both sides of each bound by integer comparisons.

The sum of principal minors of size $t$ gives the product of
nonzero eigenvalues. The checker requires this sum to be nonzero
and divisible by $\gcd(F_1(1),\Delta/Q)$. It also tests the
divisor using the actual evaluation of $Z$ at one and checks that
$F_0(1)$ divides the numerator of this evaluation. It never
cancels a common prime of the factor values.

## Cases

For $2\le p\le6$ take all positive gap lists with $p<S<2p$
based at a minimum, every admissible lift modulo $p$, singleton
pieces of period one, $\sigma=0$ and $N=2,3,4$. Of 405 matrices, 21 come
from repetitions and 12 have $0<t<N$. Quick mode stops at
$p=5$, with corresponding counts 123, 6, and 4.

For the 78 coprime laps (35 in quick mode), use $\sigma=1$ and
the maximal constant pieces. Check that the support is exactly
the set of cuts and that $Q_*=Q$. A single piece uses $N=1$
and gives $Q=\Delta$. With more pieces take $N=4$ and check
full rank and $\Delta/Q\le 2^{NB_*}$ whenever $Q>1$.

The following balanced words have $A_i=\lceil iS/p\rceil$ and
$N=g$ equal layers of period one. Each has rank one,
$|F_1(1)|=Q$, and $\gcd(F_0(1),F_1(1))=N$.

| $p$ | $S$ | $N$ | Lift | $Q$ |
| ---: | ---: | ---: | ---: | ---: |
| 25 | 35 | 5 | 2 | 115 |
| 35 | 45 | 5 | 9 | 1675 |
| 35 | 65 | 5 | 13 | 6005 |
| 56 | 91 | 7 | 5 | 1631 |
| 121 | 198 | 11 | 7 | 84997 |

The full-rank example with $(p,S,N)=(11,17,5)$ has
$\Delta=46075$, $Q=485$, and $\Delta/Q=95$. The determinant
has gcd 475 with $\Delta$. A period-four difference on the
balanced $(7,9)$ lap lowers the additive order from 1675 to
335. At $(17,27)$ a negative lift and periods $2,3,1$ give
full rank for $N=1,3,5$.

The last two tests use the
[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/examples|primitive examples]].
For every prime $P$ from 5 through 41, take $a$ the nearest odd
integer to $P(\log_2 3-1)$, $p=4P$, and $S=4(P+a)$. With
depths $0,0,1,1$ on successive layers of length $P$, the gap
word is primitive. At $N=4$ all eleven examples give rank three
for both shifts, $|F_0(1)|=2^{P+a}+3^P$, and $|F_1(1)|=Q_*=Q$. Quick mode keeps
$P=5,13$, covering both signs of $2^S-3^p$.

For $(r,\ell)=(20,23),(22,25)$, generate the two types of gap
blocks in Section 2 of the examples. Check $x_0-x_{p'}=6/11$
directly at the entrances before rotating to a minimum. For
lifts $S'$ and $S'+p'$ take successive longest pieces of periods
five and ten respectively within each mandatory layer. The checker
requires at most 14 and 28 pieces respectively. For both lifts
and both signs of $d_-=2^{S'}-3^{p'}$ it checks $Q=11|d_-|$,
$Q_*=|F_1(1)|=|d_-|$ and rank two at $N=4$.

These examples test finite identities. They do not establish
asymptotic denominator estimates or exclude integer cycles.
