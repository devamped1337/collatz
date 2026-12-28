---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/evidence
desc: |
  Exact comparisons of sublists, translations and integer
  lifts for small common blocks, and reversal of a rational
  shift before the full date.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/evidence

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|..]]

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15455_sampling_many_starts/evidence/main.py
```
or add `--quick`. Both take about one second or less,
using integer and rational arithmetic, the standard
library and the repository evidence helpers.

For four rows with slope exponents $0,2,1,1$ and real
displacements $0,13/5,4/5,8/5$ integrate the fractional
draw exactly on a grid of $45$ equal cells. Enumerate all
seven-bit words, or four bits in quick mode. Compare the
joint parity words and counted partition on the last
three rows with their separate experiment after raising
the minimum, and again after translating the common
point. Check a changed lift at every draw. The masses of
three singletons, the first pair alone, the last pair
alone, the full block, and the outer pair alone are
$(247,275,340,86,12)/960$ in full mode and
$(83,73,79,5,0)/240$ in quick mode.

For the rational shift $(4/3)^2+(4/3)^3$, check that
reversing the shift on the translated residue preserves
success two steps before the full date and that success
preserves the full odd count. The full run gets $1628$
successes over all $14$-bit words. The quick run gets
$40$ over all $10$-bit words. These are finite checks of
the [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|block law]] and
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/spectral|failure events]]. They do not test
asymptotic estimates or any infinite orbit.
