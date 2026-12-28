---
name: theory/g0_cycles/L16162_periodic_site_exponent/evidence
desc: |
  Check the entropy interval, the cut and shift inequalities and
  the exponent used in the large-growth contradiction.
tags: []
sources: []
created: 2026-12-27T10:47:08Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16162_periodic_site_exponent/evidence

[[theory/g0_cycles/L16162_periodic_site_exponent/_index|..]]

[[theory/g0_cycles/L16162_periodic_site_exponent/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16162_periodic_site_exponent/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers, exact fractions,
the repository checker and the logarithm helper in
`L16161_periodic_excess_clock/evidence/util/clock_arithmetic.py`.
It uses no data files.

**Logarithms.** Both modes bound the odd series remainder from
exponent 81, or 401 for the squared norm factor. They check
$0.693147<\ln 2<0.694$, enclose $1/\log_2 3$ and bound the
binary entropy there between 0.94995552 and 0.94995553. The
slope and curvature comparisons give the numerical cut tests.
The program checks the exponent below 0.9484 only in the argument
assuming growth exponent at least 0.9493.

**Ordered pairs.** At every length from 1 through 9 (through 5 with
`--quick`), group all starting residues modulo $2^l$ by the number
$j$ of odd steps. For each group count ordered pairs by cyclic
difference, then split by the difference of the integer corrections
$2^l T^l x-3^j x$. The sum of squares cannot increase on splitting.
The program also checks the unsplit bound after multiplying by
$(83/50)^{4j}$.

The sample checks the finite shift estimate only in these ranges.
The polynomial separation argument, completion counts and limiting
contradiction require the proof. No numerical bound on the sum
of powers of excesses is computed.
