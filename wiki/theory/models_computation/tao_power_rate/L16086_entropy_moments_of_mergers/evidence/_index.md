---
name: theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/evidence
desc: |
  Compare integer word multiplicities to the decomposition
  into two drift tests. Check the cutoff identity for a
  finite distribution using exact coefficients.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/evidence

[[theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/_index|..]]

[[theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/evidence/main.py|main.py]]: ...

***

For [[theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/_index|the moment formula]] run
from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/evidence/main.py
```
or add `--quick`. Both modes use integer arithmetic and
the shared evidence tools with no data files. Allow a few
seconds.

In [[theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/_proof|Section 3 of the proof]]
the unrestricted image density for length $l$ splits at
one drift maximum. Multiply the density by $2^l$. Count
on every class modulo $3^l$ directly from the affine
offset and separately by reversing the admissible words
satisfying both sets of tests. Check equality and mass
for $1\le l\le7$ or through $5$ in quick mode, a total
of 3279 or 363 classes.

For the algebra of (2), (4) and (6), give each start
$x$ from $N$ through $2N-1$ weight one. Record the path
through the last site before the first repeat. Take
the head at date $x\bmod\min(12,\text{path length})$.
This finite test permits arbitrary heads on the path
to exercise several mergers. Check that the only cycle
reached is $\{1,2\}$ and include both sites in the
visits after a head on that cycle.

For each integer $3\le X\le N$ no original source lies
below $X$ and the whole cycle lies below it. Thus the
finite counterpart of (6) is exact on adding back
$\sum_{y\ge X}\pi(y)L_n(m(y))$ on the right, using
head counts for $\pi$. Compare the coefficients of each
formal test value at every mass. This tests the identity
for all functions of the integer mass. Use $N=96$ or
$24$ in quick mode, giving 94 or 22 cutoffs.

No finite check gives the limiting densities, the rate
of (9) or the estimates uniform in growing orders.
