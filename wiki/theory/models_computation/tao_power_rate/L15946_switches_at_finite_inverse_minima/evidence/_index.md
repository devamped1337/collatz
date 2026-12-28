---
name: theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/evidence
desc: |
  Verify the signed core, the finite exclusion below 41,
  the external comparisons and both families of lifts.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/evidence

[[theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/_index|..]]

[[theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/evidence/main.py|main.py]]: ...

***

Run at repository root with the shared Python tools.
Allow a second.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/evidence/main.py --quick
~~~

In both modes iterate the 26 odd starts from $-11$ to
$39$ to repetition or 29. Check the core arrows and
unit ratios, find the six smallest external parents by
scanning odd sites and take the exact minimum over
the eighteen bounds in
[[theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/_proof|§3]].
It is $521/484$. Also check strict gain per triple.

Test both lists at every depth through the budget for
each budget from one to 30, or five in quick mode.
Use the least positive even parameter. Expect 73 checks
in full mode and 48 in quick mode. The sample lifts
illustrate the proof for arbitrary budgets.
