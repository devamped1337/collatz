---
name: theory/models_computation/tao_power_rate/L16116_early_and_separated_products/evidence
desc: |
  Check exact survival support and the two orders of
  summation in finite separated products.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16116_early_and_separated_products/evidence

[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_index|..]]

[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16116_early_and_separated_products/evidence/main.py
```
or add `--quick`. The checks use exact integers and the
shared Python tools. Allow a few seconds.

For the support argument of
[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_proof|L16116, Section 1]]
take $d=9$ or $5$ in quick mode. Use all neighboring pairs
starting in $[2^d,2^{d+1})$. Compare the lift floors
through odd count $3d$ with the floors reconstructed from
a direct shortcut cut at $d$, starting at the accrued
count. Check all later floors for equality on an
absorbed pair and require both outcomes of the cut.

For the sums of Sections 4–5 use 64 consecutive pairs
from 24 (eight pairs in quick mode), $N=31,32$, and
$r=2$. For every $0\le h\le N$ compare the direct
lag sum with the reversed interval sum for widths
$1,2,5,N+1$. At positive separations also compare the
ordered late sum with the telescoped formula. For the
full width at zero lag and $N=8,16,32$, compare the
finite weight in (4) with $1/8+1/(4N)$. These
are finite identities. They do not test Gaussian
tails, conditional limits, or other possible basins.
