---
name: theory/models_computation/tao_power_rate/L16117_clipped_lag_products/evidence
desc: |
  Check the exact arc and growth inequalities, compare
  visitor counts with lift arrivals, and test the boundary
  terms in the sum over triples.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16117_clipped_lag_products/evidence

[[theory/models_computation/tao_power_rate/L16117_clipped_lag_products/_index|..]]

[[theory/models_computation/tao_power_rate/L16117_clipped_lag_products/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16117_clipped_lag_products/evidence/main.py
```
or add `--quick`. Allow a few seconds. The program uses
Python integers, fractions, and the shared evidence tools.

For [[theory/models_computation/tao_power_rate/L16117_clipped_lag_products/_proof|Sections 1 and 3]]
clear powers in the growth and threshold inequalities.
Use the endpoints of the rational interval for $c$ to
bound each translated difference of the two arc endpoints
against the three nearest possible integer shifts.
These expressions are affine in $c$.

For $1\le x\le1024$ (64 in quick mode), find both first
visiting counts by direct shortcut iteration, failing if
the finite sample exhausts the step budget. Compare with
the first powers of two in separate lift iterations and
check the zero tails through two counts beyond the later
hit. In the interval between visiting counts stop at
the first remaining odd site below seven. For lengths
at least three compare the signed sum with the triple
count, subtracting twice each end bit and once each
next-to-end bit for missing incidences. Require both
orders of arrival. No check establishes an asymptotic
formula or tests a pair with a missed visit.
