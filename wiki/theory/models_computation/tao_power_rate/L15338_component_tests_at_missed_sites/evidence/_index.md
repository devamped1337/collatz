---
name: theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/evidence
desc: |
  Test the inverse endpoints on progressions, two forced
  hits, parity lifts and moving windows. Compare actual
  graphs with a vanishing and reappearing path.
tags: []
sources: []
created: 2026-12-26T06:49:01Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/evidence

[[theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/_index|..]]

[[theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/evidence/main.py
```

The [program](main.py) uses only `tools` and the standard
library. It takes a few seconds and needs no data files.

Both modes check the progression, the two eight-return
sources, fixed parity lifts, the lifting obstruction and
all 1024 bit strings for the change from windows of
eight to nine terms. All 4096 bit strings of length twelve
check the tail comparison, the split into two families of
cycles and the window intersection bound in the
[recovery proof](../recovery.md). The [interval calculation](util/intervals.py)
runs the full finite part of the [change proof](../changes.md)
in both modes. Starting with 5461 progressions, it checks
the affine identities at each retained node, splits on
parity and verifies inverse paths for whole progressions.
It checks the count at each depth and that no lower
endpoint remains uncovered. The depth-thirteen table
is copied from [[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]] for the modular comparison.

Both modes use [rational bounds](util/powers.py) to check
the entropy exponents, the margins for continued paths
below the cutoff and the eight rotations in the
[power estimates](../powers.md). They also construct a
suffix of nineteen inverse parents and replay it on five
lifts of its starting point.

Full mode also inverts directly at three depths on two
successive ternary periods per depth. It checks sample
binary classes at date 128 against three lists of shifts,
using fixed seeds. It draws the graphs for $i=2,3,4$
to check the example at $5083$ and the two shorter graphs
at the different cutoff $100023$ for the example at $7033$.

The estimates of limiting frequencies and weighted sums
use the [proof](../_proof.md). The computation does not
estimate the unknown limiting fractions.
