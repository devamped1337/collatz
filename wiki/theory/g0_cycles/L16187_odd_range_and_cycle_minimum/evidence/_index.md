---
name: theory/g0_cycles/L16187_odd_range_and_cycle_minimum/evidence
desc: |
  Check the integral bounds, short rational approximations
  and both ranges in the odd-site strip estimate.
tags: []
sources: []
created: 2026-12-27T11:49:47Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16187_odd_range_and_cycle_minimum/evidence

[[theory/g0_cycles/L16187_odd_range_and_cycle_minimum/_index|..]]

[[theory/g0_cycles/L16187_odd_range_and_cycle_minimum/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16187_odd_range_and_cycle_minimum/evidence/main.py
~~~

Allow several seconds. The program uses exact integers and fractions,
the repository checker and the L16185 helper for the unit floor and
logarithms. It needs no external data.

**Minimum.** The program checks the factorial fractions, the growth
factor and the least common multiples through 10,000. It verifies the
integral bound on 114 terminal intervals by rational subdivision and
checks the numerical residue estimate and large-index slope and
intercept. At each of the 4,079 indices from 17 through 4,095 it
checks a coprime approximant against both endpoints of the logarithm
enclosure. The odd series uses scale $2^{10000}$ with a rounding
allowance of one unit per term and one for the tail.

**Odd range.** Both modes check the 665-point grid, occupancy at
most 187, the error from the minimum and the size, endpoint and
slope inequalities at 17 and 4,096.

**Quick mode.** With `--quick` the least common multiples stop at 256
and the approximants at index 64, with scale $2^{512}$. The integral
mesh is unchanged. The full finite interval requires the default run.

The integral identity, sign, separation and cycle comparisons are
analytic steps in the proof. The calculation concerns the range among
odd sites.
