---
name: theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/evidence
desc: |
  Compute tilted minima and visits to seven. Check the capacity
  of each run and the positive increments of adjusted counts.
tags: []
sources: []
created: 2026-12-26T23:11:48Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/evidence

[[theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/_index|..]]

[[theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/evidence/main.py
~~~
or add `--quick`. Both modes take a few seconds or less
using integer arithmetic, the standard library and the
repository evidence helpers.

Use $n=1,5$ with $1\le j\le128$ or $1\le j\le48$ in quick
mode. Require each sampled path to reach one within $8192$
steps. The subsequent sites alternate between one and two.
Hence the first minimum can be found exactly by comparing
$2^t(T^t x_j)^{16}$ through that first visit. The same
prefix settles whether the path ever visits seven.

At dates $4,8,12$ group adjacent positions with equal site
and adjusted count. For each type of record, delete positions
with earlier finite dates. Check constancy on retained members
and the bound on changes. At widths $0,1,3,6$ use $w_j=2j$,
taking the adjusted count as the prediction being tested
and infinite error on a miss. Check both fit bounds including
the cost of deletions, the identity counting complete
subwindows and the midpoint assignment on each run.
Finally check the lower bound on the sum of positive
increments at the minimum and the squared moment inequality.

These checks test finite steps of
[[theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/_proof|the proof]]. They do not test convergence
or establish an asymptotic bound.
