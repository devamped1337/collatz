---
name: theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/evidence
desc: |
  Compare two constructions of the moving list and
  recover first-hit masses by binomial convolution.
  Check complete laps on the cycle of one.
tags: []
sources: []
created: 2026-12-26T23:06:17Z
updated: 2026-12-26T23:06:17Z
---

# theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/evidence

[[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_index|..]]

[[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/evidence/main.py
```
or add `--quick`. Both modes use exact Python integer
and rational arithmetic with the shared evidence tools.
Allow a few seconds per run.

For [[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_index|L15643]] build the table in increasing order of
starts. Separately record the least visitor to every site
through the horizon and keep the earliest candidates
in each octave. Compare the site, start, and date at
every threshold from one through $\min(6,H)$, for
$2\le H\le32$ in full mode or $2\le H\le12$ in quick
mode.

For $\{1\},\{2\},\{3,5,7\}$, and $\{4,8,9,11\}$ enumerate
all inputs through $2^d\max A$ up to depth $d=9$ or $6$
in quick mode. The size bound follows by iterating
$T(x)\ge x/2$. Form the signed source from their first
visits, then convolve each row with the binomial kernel
in [[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_proof|the proof, (3)]]. Compare every entry with
an independent inverse enumeration followed by a forward
test for earlier hits. On the two singleton sets check
that adding whole laps to the first-visit sum reproduces
all visits.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Tables | 176 | 56 |
| Selected labels | 349 | 53 |
| First-visit cells | 495 | 252 |
| Lap cells | 110 | 56 |

The known cycle has zero excess. It tests the exact lap
decomposition only. No extra cycle, escape, or limiting
formula is tested.
