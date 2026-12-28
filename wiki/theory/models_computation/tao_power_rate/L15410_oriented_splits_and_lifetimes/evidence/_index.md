---
name: theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/evidence
desc: |
  Check the finite cut inversion, conditional variation bound,
  pair drift and adjacent-gap product on complete prefix trees.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/evidence

[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|..]]

[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/evidence/main.py
```
or add `--quick`. Both runs take about a second or less and
use exact integers with the repository evidence harness.

For shifts $(0,1)$, $(0,1,2,5)$, $(0,3,6,9)$ and
$(0,1,9,32,257)$ take all low words from depth zero through
ten, through seven in quick mode. Compute the counts for both
children by iterating each shifted start. Evaluate the width
of every directed cut from the minimum above and maximum below.
Adding widths over all subsets of each side recovers the
appropriate difference of subfamily maxima and hence the range.

The [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof|fair proof]]
bounds the sum of absolute changes in conditional mean width
by twice the number of mixed levels. The program tests this
inequality and the exact absolute-gap drift of every pair on
the two children. On every strictly ordered triple it checks
that the adjacent-gap product stays nonnegative and its
conditional mean cannot increase. Each family of at least
three rows has instances of strict loss.

For the pair the two signs have equal total weight. For
$(0,1,2,5)$ the sums of widths over all depth-eleven words
are $663$ for the first row alone above the rest and $427$
for the reverse orientation. At depth eight these sums are
$74$ and $51$. These are finite sums. The check gives no
bounds for the limiting coefficients, integer transfer or
conditional path and lifetime laws.
