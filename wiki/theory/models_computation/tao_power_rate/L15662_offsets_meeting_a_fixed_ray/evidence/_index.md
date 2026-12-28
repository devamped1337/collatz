---
name: theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/evidence
desc: |
  Check exact first-hit shifts, literal endpoint equality and
  the range of the union with the extended power window.
tags: []
sources: []
created: 2026-12-26T23:11:48Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/evidence

[[theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/_index|..]]

[[theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/evidence/main.py
~~~
or add `--quick`. Both modes take a few seconds or less
using integer arithmetic, the standard library and the
repository evidence helpers.

Take $n=1,7$, $B=6,9$ and $B^2\le j<B^2+12$. Quick mode
uses only $B=6$. Use $(p,q,r)=(0,0,0),(2,1,1)$ with
$s=1,\ldots,21,31,47$. The last two offsets have strictly
positive count shifts. Both cycle sites and shifts of
both signs occur.

Recover each shift and cycle site from the first hit of one,
then check all preliminary endpoints. Compare direct lifted
trajectories with the reduced powers and check that adding
the adjusted counts preserves the number of classes.
Check the range and the equivalence of agreement on the union
with the two individual agreements. Among $2208$ families,
$15$ have literal agreement and $316$ differ in success from
the extended unlifted window. In quick mode these counts
are $3$ and $156$ among $1104$ families. The difference
counts illustrate why the proof compares probabilities.

These checks test finite steps of
[[theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/_proof|the proof]]. They do not test convergence
or establish an asymptotic bound.
