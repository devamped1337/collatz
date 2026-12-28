---
name: theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/evidence
desc: |
  Check phase multisets in powers of finite blocks.
  Sum Ramanujan terms at every divisor and compare
  periodic sites with the signed cycle product.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/evidence

[[theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/_index|..]]

[[theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/evidence/main.py
```

or append `--quick`. Allow a few seconds. The program uses
Python integers and the shared checker.

For [[theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/_index|L16112]]
take lengths $1$ through $12$ and conductors coprime to
six through $25$. In quick mode use $6$ and $13$.
In each block raise the two-branch matrix, recording each
phase as a residue. Compare the trace at every weight
with the phase multiset from the word formula. This
includes the constant block and the all-even words.

For each word with at least one odd letter, independently
evaluate the character sums by divisor inversion at
**all** divisors of $|D|$, including those above the
block cutoff. Compare with the divisibility test, run
each integral candidate under the actual signed shortcut
map, and recover the distinct cycles. Multiply the signed
factors as truncated bivariate series. The coefficients
of $z\,\partial Z/\partial z$ must equal those of $Z$
times the trace series from the divisor sums.

The longer range includes the negative cycle of length
eleven. The shorter one reaches the negative cycles of
lengths one and three and the positive cycle of length
two. These checks reach neither arbitrarily long periods
nor the analytic continuation and radius arguments of
[[theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/_proof|the proof]].
