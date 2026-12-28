---
name: theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/evidence
desc: |
  Check unit descent, the incoming scores, three forward clocks
  and the ordinary and fractional powers of the cycle excess.
tags: []
sources: []
created: 2026-12-27T11:49:47Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/evidence

[[theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/_index|..]]

[[theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/evidence/main.py
~~~

Allow tens of minutes for the full calculation. The program uses Python
integers, exact fractions and the repository checker. The local helper
in `util/clock_arithmetic.py` bounds logarithms by summing the odd
series through exponent 79 and bounding the tail from exponent 81.
No external data are required.

**Controls.** Both modes check return words for the ordinary rule,
three changed adders, two rational starts and the multiplier five.
They verify 513 distinct shortcut sites from 7 under the last rule,
three relaxed returns from 445 and the ordinary trajectory from the
edited fixed point at $10^{12}+3$. The additional growing chains
use $q=-1$ or $q=2^s w$ for $0\le s\le8$ and $w=3,9,15,75$.
The checks cover 216 links, 37 segments of 128 steps and 2,267 edits.
These finite traces alone cannot prove escape.

**Descent.** The required range is $1\le x<417942208512$ with
$3\nmid x$. Direct descent covers odd starts from 3 below $2^{16}$.
The precursor exclusions leave ten classes modulo 27. The 24-bit prefix
table retains 286,581 triples. Joining the 17-bit suffixes selects
901,450,212 rows, including 25,450 starts at or above the cutoff. Of those,
901,450,077 require descent at or above $2^{16}$. The program jumps
by 14 steps after date 41 and fails if it exhausts the jump budget.
It checks the logarithmic bracket and determinant for the period floors.

**Charges.** The eleven incoming levels give 531,441 scores, with
39 values including zero, sum 644704528736 and maximum 864975587.
The program checks $200W<2M$. It sweeps the translated histograms
for both offsets from octave 18 through 109, checks both sample
prices at 18 and sums the coarser charges through 500. With the
geometric tail the four upward-rounded sums in trillionths must be
78231442594, 64756022787, 5690374391 and 3285106. The total must be
148681124878. The fractional-power calculation checks the powered
debits, seven duration groups, the weighted tail and the final upper
bound $2573312959/2740000000<0.94$.

**Quick mode.** With `--quick` the descent range ends before $2^{24}$.
Both offsets are sampled at 18, 110, 115 and 500. The incoming scores
and ordinary geometric tail are still checked. This mode omits the
full floor, charge totals and fractional-power calculation.

The proof gives the induction, lap partitions and passage to arbitrary
finite families. The checks do not rule out nontrivial cycles.
