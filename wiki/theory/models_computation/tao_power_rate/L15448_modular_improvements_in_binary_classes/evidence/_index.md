---
name: theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/evidence
desc: |
  Compare the greatest modular vector with the true path
  costs and count improved labels through the suffix classes
  with exact rational arithmetic.
tags: []
sources: []
created: 2026-12-26T08:10:41Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/evidence

[[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_index|..]]

[[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.

Use rational arithmetic throughout. Start at the caps and
apply the modular inequalities in parallel, decreasing
coordinates until unchanged. Every feasible vector is
bounded above by each iterate. The final vector is feasible,
so it is greatest. Require stabilization within 128 rounds
for these examples.

Separately use the ordinary path from each label to one.
Accumulate costs without clipping until the starting label,
where one takes the lesser of the cost and cap. Require
a recorded continuation within 256 steps for each path.
Compare all coordinates above one, including the label
representing zero. For each binary class count again using
the suffix progression of [[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_proof|the proof]]. One counts the
smallest representative separately. Advancing by nine
binary steps in the original interval changes the suffix
input by $9\cdot3^{J_k}$. Compare with a direct tabulation
in all joint classes, including empty ones.

Full mode takes $k=0,2,4,6$ and $q=81,203,205,729,2047$.
There are $5,11,11,27,71$ improvements respectively.
Quick mode uses the first three moduli and $k=0,2,4$.
Both check inclusion of the improved sets as the modulus
increases, the first set $\{2,3,4,5,8\}$ and the leading
labels $3,7$ at $203,205$. The samples test neither a rate
of convergence nor the limiting coefficient.
