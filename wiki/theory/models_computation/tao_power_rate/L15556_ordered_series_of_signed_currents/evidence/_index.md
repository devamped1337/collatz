---
name: theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/evidence
desc: |
  Compare strict visitor loads with the cut at the first minimum.
  Check both signs of the inverse path construction, all trit
  lifts at the chosen moduli, loop differences, and the paths
  used to separate five from one.
tags: []
sources: []
created: 2026-12-26T11:48:49Z
updated: 2026-12-26T11:48:49Z
---

# theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/evidence

[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_index|..]]

[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/evidence/main.py
```
or add `--quick`. Both runs use exact integers and rationals
and take a few seconds or less.

## Strict paths

Count all new strict minima using $2^i(T^ix)^{16}$, stopping
when even the lower bound $2^i$ precludes improvement.
Separately test the literal path to each target $z$. A positive
arrival time $t$ requires $x^{16}>2^t z^{16}$, giving a finite
stopping rule. Compare all loads from literal paths to the sum
over cuts in (7) of the [[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_proof|proof]], with the
density at each cut replaced by its finite count. Check the
divergence against the starting atoms less all the mass at the
root. Include targets three and nine, whose only visitors are
their successive doubles and themselves.

For roots $1,5,7,19,85$ the counts through $1024$ are
$1024,774,165,170,23$. The quick cutoff $256$ gives
$256,188,39,44,4$. The loads to five and $85$ both avoid
the arrow out of five. The finite path from $85$ to one is
checked directly.

## Sparse paths

In the [[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/sparse|sparse comparison]] use the least
allowed trit precision for $e=0$ at each $q$. Compare the
joint transition counts on the next unit and the date residue
for all three lifts of each unit. Check uniformity, compute the
two-step loop offset by both composition and the explicit formula,
and check that the differences of these offsets generate all residues.
Both signs use $q=1,5,7,19,35$ in quick mode. The full run adds
$11,13,17,25,49,65,73,91,95,125,163,1387$.

With $s=17/13$ take six successive inverse odd steps from
$1,5,7,85$ at each sign, alternating the two rounding directions.
Check the conditional rounding mean, the forward edge, and the
scaled state. Check the two negative-offset cycles directly.

These tests cover finite counts, paths, and transitions. They
do not test convergence, uniform estimates in a growing range,
or the existence of separate components for the full plus graph.
