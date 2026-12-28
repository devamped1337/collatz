---
name: theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/evidence
desc: |
  Check integer comparisons for the span of strict visits
  and disjointness at a fixed date off cycles.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/evidence

[[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/_index|..]]

[[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/evidence/main.py
~~~

For each of 4096 starts, inspect all strict records through
shortcut step 128. At six targets construct paths from
starts through 2048. Test first dates on the cycle and
on nonperiodic branches separately. For example, both
1 and 4 first reach 2 at date one.

The limits require the [[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/_proof|proof]].
