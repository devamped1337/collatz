---
name: theory/g0_cycles/L16006_cycle_ceiling/evidence
desc: |
  Check the two descent ranges, the short ceiling bound, the
  weighted sums for powers one and 51/52 and the constants
  used in the entropy and period estimates. Test the integer
  hypotheses on edited maps and odd-denominator cycles.
tags: []
sources: []
created: 2026-12-27T06:31:49Z
updated: 2026-12-27T06:31:49Z
---

# theory/g0_cycles/L16006_cycle_ceiling/evidence

[[theory/g0_cycles/L16006_cycle_ceiling/_index|..]]

[[theory/g0_cycles/L16006_cycle_ceiling/evidence/main.py|main.py]]: ...

***

Run from the repository root with its Python environment.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16006_cycle_ceiling/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L16006_cycle_ceiling/evidence/main.py --quick
```

Allow about twenty seconds in full mode and a second in quick mode.
Both use integer and rational arithmetic with no input files.

Both modes test a strict drop within 1000 steps at each odd start
from 3 through 294911. They sum the short bound over octaves 15
through 400 and add the geometric remainder. In units of $10^{-12}$
the two contributions are 961919560568 and 41533303. Both modes
also check the logarithm enclosures, the neighboring fractions
for the period estimate and the power inequalities. Quick mode
omits the larger descent range and uses only rows 30, 39 and 125
of the weighted sums. These exercise the eight height thresholds,
the single threshold and the binomial count respectively.

Full mode checks descent below $9\cdot2^{30}$ by the
[[theory/g0_cycles/L16006_cycle_ceiling/_proof|induction and residue sieve]].
It retains 46611 prefixes, selects 41224502 rows and checks the
41224231 at or above $2^{16}$. Reaching the limit of 128 additional
blocks of 14 steps fails the check. The weighted calculation packs
cost counts through octave 124 and checks the digits directly at
30, 39 and 124. It uses binomial counts through 600 and bounds the
remaining geometric sums. It checks the three contributions and
their totals in units of $10^{-15}$, namely 385966377024633 for
power one and 995353122642496 for power $51/52$.

Both modes replay the odd gaps for $3x-1$, $3x+5$, $3x+7$,
$5x+1$, the ordinary cycle at one and the rational starts $1/17$
and $19/5$. They check 513 distinct shortcut sites from 7 for
$5x+1$, three edited laps from 445, the fixed point inserted at
$10^{12}+3$ and its ordinary first hit of one at step 162. They
also test 216 congruence links and 37 edited chains of 128 steps.
These finite controls illustrate the roles of integrality and
the exact successor rule. They give no divergence conclusion.

The partition of a lap, the bounds on the
infinite tails and the summability at the entropy endpoint require
the mathematical argument. L526 and L529 remain open.
