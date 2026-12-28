---
name: theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/evidence
desc: |
  Compare the two positive sums with the signed cutoff.
  Check first active powers and exact coefficients on
  the tree of first visits to one.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/evidence

[[theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/_index|..]]

[[theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/evidence/main.py
```
or add `--quick`. Both modes use integer and rational
arithmetic and take about a second or less.

For every integer cutoff from one through 256, compute
membership in the first active set by iterating $P$ on
successive doubles up to the cutoff. Compare the signed
sum with the two terms on the right of (1). Quick mode
stops at 64.

Build the tree of first visits to one through date 23,
omitting the odd predecessor of two. On all 2023 starts
compare the first positive exponent and one further
doubling with the forward excess and its maximum through
the departure from one. Check the product by multiplying
the individual odd factors. Sum the reciprocal masses
using $P$ and compare with the coefficients of (11)
in the proof for all 144 pairs $n\ge0$, $k\ge1$,
$2n+k\le23$. The tree supplies every needed source
since $i<n$, $l\le k$ give $2i+l-j\le2n+k-2$.
Quick mode takes date 13, 117 starts, and 49 pairs.

These checks do not test any limit, complex convergence,
or the existence of nonvisitors.
