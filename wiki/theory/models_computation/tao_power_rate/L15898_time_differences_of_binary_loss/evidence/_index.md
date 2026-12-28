---
name: theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/evidence
desc: |
  Compare time differences of a finite forced rotation
  with the lag kernels for orders one through three.
  Check consecutive crossing sums on the same inputs.
tags: []
sources: []
created: 2026-12-27T03:51:07Z
updated: 2026-12-27T03:51:07Z
---

# theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/evidence

[[theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/_index|..]]

[[theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/evidence/main.py
```
or add `--quick`. The driver uses the repository tools
and exact rational arithmetic. Both modes take a few
seconds or less.

Use starts from one through 31 for the initial source
and for each signed source, through date 16. Quick mode
uses starts through nine and date six. This truncates
the sources of the recurrence, so its output is a finite
forced rotation. It need not agree with the loss from
a cutoff on the original starts.

At phase multipliers $1,4/3,7/4$, retain all the
rotated phases needed by the recurrence. For each
start in the signed source compare the sum of individual
crossings through each available date with the direct
sum over the interval between the first and last heights.
Then propagate the signed terms by repeated two-point
averaging. Take ordinary first, second, and third
differences of the output and compare each with the
sum against the coefficients of the
[[theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/_proof|lag kernels in Section 3]],
including the initial lags shorter than the order.
These checks test identities in the proof. They do
not test the infinite sums or the limiting value of
the phase mean.
