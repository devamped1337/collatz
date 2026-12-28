---
name: theory/g0_cycles/L16161_periodic_excess_clock/evidence
desc: |
  Recompute descent below the cycle floor, the period bounds and
  all five charges for the total excess. Check the scope of the
  odd-step rules on explicit controls.
tags: []
sources: []
created: 2026-12-27T10:47:08Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16161_periodic_excess_clock/evidence

[[theory/g0_cycles/L16161_periodic_excess_clock/_index|..]]

[[theory/g0_cycles/L16161_periodic_excess_clock/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16161_periodic_excess_clock/evidence/main.py
~~~

Allow several minutes for the full calculation. The program uses
Python integers, exact fractions and the repository checker. The
local helper in `util/clock_arithmetic.py` encloses logarithms by
summing the odd series through exponent 79 and bounding the tail
from exponent 81. No external data are needed.

**Controls.** Both modes check the odd gaps, distinctness and returns
for the native lap, the three changed adders, two rational starts and
the multiplier five. They test 513 distinct sites from 7 for the last
map, three relaxed returns from 445 and the edited fixed point at
$10^{12}+3$ against its ordinary trajectory. The growing chains
use $Q=-1$ or $Q=2^s w$ with $0\le s\le8$ and $w=3,9,15,75$.
The program checks 216 link tests, 37 segments of 128 steps and
2,267 edits. The finite traces alone do not establish escape.

**Descent.** The full range is $1\le x<3\cdot2^{33}$. Direct steps
check odd starts from 3 below $2^{16}$. The two precursor exclusions
leave five classes modulo nine. The 22-bit prefix and 15-bit suffix
tables select 100,770,807 candidates, of which 100,770,563 are
at or above the direct range. The program checks strict descent
there, jumping in blocks of 14 steps after date 37. Exhausting the
jump limit fails the run. The logarithm and determinant checks
verify the two rational endpoints used for the period floors.

**Excess.** Sliding windows of two widths retain multiplicities
and count residues modulo 512. The program checks 1,460 nonempty
pairs of window estimates, compares three examples exactly and
sums the charges with upward rounding. The five sums in trillionths
must equal 146244425910, 119266018684, 3474250145, 6051951361
and 2173761, with total 275038819861. Replacing the factor 5
by $41/10$ in the geometric estimate saves more than one unit
relative to its rounded charge.

**Quick mode.** With `--quick` the descent range ends before $2^{22}$.
The program computes the charges at indices 50, 80 and 145, the
complete sum from 146 through 154 and the tail from 501. It checks
the same three window examples and strict tail saving. This mode
does not verify the full floor or total.

The induction, clock partition and reduction to these finite sums
are in the proof. The calculation leaves open the existence of
nontrivial positive cycles.
