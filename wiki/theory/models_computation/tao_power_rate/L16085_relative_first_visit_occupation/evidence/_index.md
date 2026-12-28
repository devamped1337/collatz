---
name: theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/evidence
desc: |
  Compute the second sign by an exact survivor recurrence.
  Compare strict cuts and the walk convolution with
  first visits at small targets.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/evidence

[[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_index|..]]

[[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/evidence/main.py|main.py]]: ...

***

For [[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_index|the occupation estimates]]
run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/evidence/main.py
```
or add `--quick`. Both modes use exact integer and
rational arithmetic, the shared evidence tools and no
data files. Allow a few seconds.

Both modes run the full recurrence in
[[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_proof|Section 4 of the proof]].
The sum of twice the quadratic coefficient on surviving
words of length 120 must be
$-284390118848546491369273711176084476$. Each step
adds the counts at the two possible preceding states,
then imposes the strict prefix inequality by integer
powers. The proof bounds the sign of every later
crossing.

For $G=1$ take $y=1,5,7,11,13,17,23$ through depth 10,
or $1,5,7$ through depth 6 in quick mode. These sites
reach the cycle of one, with only one itself on the
cycle. Enumerate starts through $2^{\rm depth} y$, which
covers every first visit in range since $Tx\ge x/2$.
Compare the forward cuts with strict inverse paths from
each observed cut. Check (5) on every singleton count
pair of total size at most the depth. Counting separately
per target gives 17 cuts, 3 nonunit cuts and 140 pairs
occupied by odd visitors, or 7, 2 and 16 in quick mode.

These finite examples do not test the estimates at large
targets, the strict input theorems or the limiting orders.
