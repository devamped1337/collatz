---
name: theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/evidence
desc: |
  Test suffixes of first stops and shorter adjacent
  witnesses, including an even designated site.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/evidence

[[theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/_index|..]]

[[theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the
shared tools. The full check takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/evidence/main.py --quick
~~~

Use starts through 2048, or 256 in quick mode. Take
the designated sets $\{1,5\}$ and $\{1,8\}$. Membership
of a site $x$ in the tilted set is determined by testing
sixteenth powers through sixteen times its bit length.
Every later tilted value exceeds $x$.

At every cut, restart from the cut site and compare the
sum of the clocks and product of the marks with the
unbroken path. For odd starts whose neighbor agrees
in count and site before either stop, remove the
neighbor's initial halvings. Check the new stop,
duration, count and interval containment at $L=1$.
Use exact integers for the entropy, time and tail
inequalities in the
[[theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/_proof|proof]].
These tests do not establish the asymptotic estimates
or either clock hypothesis.

| Second target | Quick cuts | Full cuts | Quick shortenings | Full shortenings |
| --- | ---: | ---: | ---: | ---: |
| 5 | 7,052 | 86,810 | 23 | 229 |
| 8 | 7,229 | 88,335 | 23 | 229 |
