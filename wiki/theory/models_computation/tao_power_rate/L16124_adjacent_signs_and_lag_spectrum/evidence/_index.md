---
name: theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/evidence
desc: |
  Compare the four lag formulas with exact phase averages
  in six models. Check opposite signs on neighboring starts.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/evidence

[[theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/_index|..]]

[[theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/evidence/main.py
```
or add `--quick`. Allow a few seconds with exact Python
integers, fractions, and the shared evidence tools.

For [[theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/_index|L16124]] enumerate a common angle on
circles of 700 and 1001 points with arcs of 291 and 416
points. Use the zero row, the cyclic word $101001010010$,
and up to three displaced rotations. Include separate
models with each exceptional type absent and one with
both present. Compare the covariance from direct counts
with (1) at lags zero through 24, or through three in
quick mode. Check both combinations and the first lag.
Compare adjacent products to opposite signs in the first
30 bits on starts $x,x+1$ with $1\le x\le1024$, or
through 64 in quick mode.

The finite models have rational rotations and atomic
marks. They test the overlap algebra, without testing
the asymptotic inputs, the spectral recovery limits, or
the existence of any exceptional component.
