---
name: theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/evidence
desc: |
  Compare the interval search with backward paths using
  exact heights for six odd and even targets.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/evidence

[[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/_index|..]]

[[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/evidence/main.py
~~~

At each target use one through nine odd departures and
five dates starting at twice that count. The forward pass
starts in the offset interval. The inverse pass starts at
the target and enforces the lower height at every step.
All six targets have nonempty examples.

The limits require the [[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/_proof|proof]].
