---
name: theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/evidence
desc: |
  Enumerate one ternary period of inverse rows. Test
  the ordering, adjacency, and translated hits in
  finite stages on both sides of a rotation.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/evidence

[[theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/_index|..]]

[[theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The driver uses the repository tools and exact integer
and rational arithmetic.

For each $1\le A\le5$ (quick mode through two), enumerate
by forward iteration all starts reaching targets
$3^A\le y<2\cdot3^A$ in $A$ steps. Since $x\le2^Ay$
this is exhaustive. Check the mean of every weighted
count over this complete period against the binomial
mass. At each target take zero, one, and four further
steps and phase multipliers $1,3/2,y,y+1/3$. Compare
the resulting crossings from the original starts with
the weighted rows in
[[theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/_proof|the proof of (15)]].

For $r=2,3,4$ (quick mode just two) use rational rotations
with error $|qv-a|=1/q'$ in a single stage with $D=2q$.
For upper approximations take $q=24r+1$, $q'=q^2-1$,
and $a=q-1$. For lower approximations use $q=r^2$,
$q'=(50r+1)^2$, and $a q'\equiv-1\bmod q$. Thus
$H=\sqrt{qq'}$ is integral in the lower construction.

Check the ordering of dates and adjacency of the intervals.
Test the designated index on each upper date and every
index in the prescribed class within $H/4$ of the chosen
index on each lower date. Check the crossing and distance
from the binomial center for moving phases at shifts
zero, one, and the last shift in the window, then at
fixed phases $1/3,2/7,1/(2q')$ with dates chosen by
modular inversion. The last phase tests a half-grid tie.
These finite checks do not establish the denominator
conditions or the limits for irrational rotations.
