---
name: theory/g0_cycles/L16167_radial_gap_polynomial/evidence
desc: |
  Check marked words, rotated labels on several grids, and
  two rules with edits. Verify the arithmetic for the power
  difference bound and test the radial bound with the sum
  of absolute coefficients.
tags: []
sources: []
created: 2026-12-27T10:45:09Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16167_radial_gap_polynomial/evidence

[[theory/g0_cycles/L16167_radial_gap_polynomial/_index|..]]

[[theory/g0_cycles/L16167_radial_gap_polynomial/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16167_radial_gap_polynomial/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers and
fractions, the local gap arithmetic, and the seven groups in
`scripts/collatz_controls.py`. Smaller ranges below apply with
`--quick`.

**Labels and rotations.** Check the error at each odd edge and
the resulting affine sum at all 103 cuts of the 19 closed paths.
These include the ordinary lap from one, the three offsets
$-1,5,7$ at multiplier three, the rational starts $1/17,19/5$,
the multiplier-five laps, the three changes on the path from
445, and the fixed point imposed at $10^{12}+3$. The additional
offset-five starts are $1,23,187$, and the additional offset-seven
start is $7$. The ordinary trajectory of the imposed fixed point
must first hit one at step 162. The first 512 odd transitions
from seven under $5x+1$ must give 513 distinct odd sites.
A denominator of one for the formal return does not by itself
validate any supplied labels.

**Edits.** For odd $x$ with $m\mid x+1$ add $Q$ to the shortcut
image when $(x+1)/m$ is odd. For $(Q,m)=(-1,2)$ check 64 steps
from each of $5,7,11,13,17,23$. For $Q=2^s w$ and $m=2^{s+1}$
take $w=3,9,15,75$ and $0\le s\le8$ (through 3 in quick mode).
From each of the same six starts, check that exactly one
$T(x)+kQ$, $0\le k<m$, reaches the required congruence after
$s$ ordinary steps. Raise that output by multiples of $3m$
if necessary to reach five, then check 64 edited steps.
Test the growth, congruences, and error sum. These finite
traces do not establish divergence.

**Polynomials.** At each $1\le S\le12$ (through 8 in quick
mode) take all $S$-bit masks with the low bit set, marking
that bit as the first odd departure. The full counts are
4,095 masks, 653 ceiling words, and six positive integral
returns, all repetitions of gap two. For these masks and
the closed controls, test the modular evaluation, forced
geometric factor, cyclotomic multiplicities, prime lifts,
collision bound, and saturation of the common divisor.
For $1<U/P<2$ compute the absolute resultant with $h=1$
and $a$ a nearest integer to $U/P$. Elimination uses bordered
minors with exact divisions. Compare against the bound with
$p$ in place of the measure and check divisibility by the
residual charge.

For the radial inequalities before and after removing the
geometric factor, replace the circle maximum of the residual
by the sum of absolute coefficients. This weakens the tests.
Bound the signed square-root sum above on the grid $2^{-24}$
using integer square roots with the rounding chosen by sign.
For the logarithm remove powers of two, using the first ten
terms of the odd series for $\ln 2$ to justify the lower bound
$693147/10^6$. On the remaining factor $u\in[1,2)$ use the
first five positive terms at $(u-1)/(u+1)$.

**Power difference.** Check the least common multiple bound
through 10,000 (500 in quick mode), the induction constants,
and all 20,000 intervals of length $1/10000$ on $[2,4]$
(every twentieth in quick mode). Use the larger absolute
endpoint value for each affine numerator factor and the
left endpoint for the denominator. Check both final power
comparisons by rational arithmetic. Full mode is needed for
the complete finite part of the integral argument. These
checks do not establish the analytic estimates or the
asymptotic cycle alternatives.
