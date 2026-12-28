---
name: theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/evidence
desc: |
  Test the positive expansion on selected odd runs,
  divide out common factors and build large ternary
  divisors in formal gaps.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/evidence

[[theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/_index|..]]

[[theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/evidence/main.py|main.py]]: ...

***

At repository root use the shared tools. Allow a few
seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/evidence/main.py --quick
~~~

Choose two or four of the first seven odd runs from
each positive odd seed below 1024, or 128 in quick
mode. This gives 28,672 or 3,584 selections. Check
the expansion of [[theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/_proof|§1]]
at each selected exit, then remove the powers of
three and five and test the common division in §2.

Build formal gaps by the backward choices in §3.
Use next depths $24,32,48,64,96,128,256$, or the first
two in quick mode. Check the integer preimage of zero,
the ternary power in the gap numerator and both cost
comparisons using integers. Expect 31 checks in full
mode and 11 in quick mode. These examples do not
verify the scale count or its hypothesis (H).
