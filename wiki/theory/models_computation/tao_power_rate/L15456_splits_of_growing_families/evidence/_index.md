---
name: theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/evidence
desc: |
  Check integrated cut errors, the endpoint comparison
  and the ordinary time at a stopping date using integer
  arithmetic on complete binary periods.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/evidence

[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|..]]

[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/evidence/main.py
```
or add `--quick`. Both runs take about one second or less
using only the standard library, repository evidence helpers
and exact integer arithmetic.

Use six rows with exponent and intercept pairs
$(0,1),(0,4),(1,0),(1,11),(2,7),(2,14)$.
The full run enumerates $12$-bit words and the quick run
$9$-bit words. At each prefix of lengths $1,3,6$, compare
the old width vector with the sum of all continuation
vectors after scaling the old one by the number of
continuations. The first norm of the difference must be
at most four times the sum of the negative adjacent gaps
in the old order. The numbers of words with a descent
are $3717,3604,3078$ in full mode and $455,428,333$ in
quick mode. The same enumeration checks persistence of
old equalities and the edge and endpoint inequality
used in (7) of [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|the proof]].

For every input word, compare the ordinary sites for
all eight offsets in a three-bit lift with the sites
recovered by stopping two dates before the target or
one date before on an overshoot, then continuing each
shortcut row on its remaining ordinary clock.
The checks do not estimate limiting masses, the law
of the retained trial, or the fate of any orbit.
