---
name: theory/g0_cycles/L16169_cancellation_on_ceiling_words/evidence
desc: |
  Check order-six cancellation, reversal, and primitive
  ceiling words with composite block counts. Compare the
  exact numerator and denominator with the factor formulas
  and follow the reduced rational labels.
tags: []
sources: []
created: 2026-12-27T10:45:09Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16169_cancellation_on_ceiling_words/evidence

[[theory/g0_cycles/L16169_cancellation_on_ceiling_words/_index|..]]

[[theory/g0_cycles/L16169_cancellation_on_ceiling_words/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16169_cancellation_on_ceiling_words/evidence/main.py
~~~

Allow a few seconds. The program uses Python integer arithmetic
and the polynomial and phase routines in
[[theory/g0_cycles/L16167_radial_gap_polynomial/evidence/_index|the radial polynomial checks]].
The logarithmic enclosure in the short polynomial example
uses exact fractions.

**Small words.** For the six blocks with $(P,U)=(3,5),(5,8)$,
and $(17,27)$, check primitivity, orders $1,2,3$ active and
order six missing, the exact common divisor and denominator,
and the ceiling status. The first pair is off the ceiling.
For gaps $1,1,1,1,1,1,2,5$ check the deviation list, the
factor of order six at seven, and the reduced denominator
233. For the word from 17 under $3x-1$ compare the reciprocal
polynomial and the numerators before and after reversal.
Both modes use all these examples.

**Balanced layouts.** At each $P$ use $U$ equal to the bit
length of $3^P$. The pairs of period list and $P$ are
$$
 \begin{aligned}
 &((2,3),5),\quad ((3,4),5),\quad ((4,5),29),\\
 &((7,8),41),\quad ((2,3,5),41),\quad ((3,4,5),94),\\
 &((2,5),17),\quad ((2,7),17),\quad ((2,7),29).
 \end{aligned}
$$
With `--quick` keep the four layouts with $P\le17$.
The last three pairs test respectively
a common factor five of $M$ and $V$, a residual charge five,
and a common factor seven of $V$ and $Z_*$.

Build the full position list and check strict ordering,
the ceiling, and failure of the translation associated with
each prime divisor of the block count. Compare the numerator
with the sum over the moved ranks. Check the residual polynomial
by monic division and remove any cyclotomic factors. Compare
the direct common divisor and reduced denominator with the
predicted products. For $P=94$ the bit lengths must be 8,939
and 1,490 for $D$ and $Q_w$ respectively. On the reduced grid
follow every odd step, checking exact division, oddness,
coprimality, return, and maximum below eight times the minimum.
The grid denominators exceed one. No positive integer cycle or
asymptotic denominator estimate follows from these examples.
