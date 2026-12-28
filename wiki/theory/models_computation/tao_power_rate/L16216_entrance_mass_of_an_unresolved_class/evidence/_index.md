---
name: theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/evidence
desc: |
  For three finite ceilings compare the sum over external
  parents with the internal subtraction. Test survival by
  two methods.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/evidence

[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_index|..]]

[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/evidence/main.py
~~~

At ceilings 27, 81, and 243 compute exterior gap tails
by summing a full period. Group by exit site or cycle.
Compare the mass surviving through $N$ odd steps with the
result of moving the initial weights $N$ times and dropping
each exit, where the ceiling is $3^N$.

The limits require the [[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_proof|proof]].
