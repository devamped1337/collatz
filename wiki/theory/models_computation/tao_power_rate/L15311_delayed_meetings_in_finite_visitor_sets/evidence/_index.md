---
name: theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/evidence
desc: |
  Check the rational weight margin and the tail inequalities.
  Replay simultaneous meetings and early avoidance on two
  finite examples.
tags: []
sources: []
created: 2026-12-25T05:53:09Z
updated: 2026-12-25T05:53:16Z
---

# theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/evidence

[[theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/_index|..]]

[[theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/evidence/main.py
~~~

Both modes run the same checks in a few seconds or less.
The [program](main.py) uses the repository checker, Python
integers, and exact fractions. It verifies the power bounds
for both parent sums, the weight injection and its remaining
margin, the estimate for late arrivals, and the numerical
inequality for discarding short odd histories in the
[proof](../_proof.md).

With $y=1574549$, its odd parent $1049699$, and shifts from
$-2$ to $2$, check the site and odd count at $g+16$ and the
first visit to one in both clocks. For $1143,1155,1167$
check the common site and odd count at date 17, that only
$1155$ visits $1733$, and that the first three sites from
each start are absent on both other paths through one.
After one, only one and two occur. These examples illustrate
the meeting conditions. The existence and weight estimates for
growing parameters rely on the proof.
