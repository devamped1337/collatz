---
name: theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/evidence
desc: |
  Recompute the winning source at every depth through 52 on
  113 targets. Check the growth bounds, both phases of pair
  cancellation, the telescoping sum, and arithmetic margins.
tags: []
sources: []
created: 2026-12-27T08:01:42Z
updated: 2026-12-27T08:08:57Z
---

# theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/evidence

[[theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/_index|..]]

[[theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/evidence/main.py
```
or add `--quick`. Expect seconds with the project checker,
integer arithmetic, and exact rational arithmetic.

Full mode uses the units from five through $251$, the target
$1969$, and the least positive odd representatives of
$23y\equiv c\bmod 3^{k+1}$ for $c=7,11$ and $4\le k\le30$.
Remove duplicates. Use all 113 targets through depth 52.
Quick mode uses the units from five through $29$ and $1969$
through depth twelve.

Given the winner $z$ of duration $h$ at depth $i-1$, take
its least direct unit predecessor. By the
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|comparison of L14166]],
a better source at depth $i$ must have duration $h-v\ge i$
for some $v\ge1$. It is the quotient on dividing $z$ by
$3\cdot2^v$, with positive remainder less than $2^v$.
The endpoint $2^v$ is excluded by oddness. Test each unit
candidate by forward iteration and compare the normalized
values by integer cross multiplication. Check the depth-eight
winner at $1969$ and require at least one decrease in duration.

At every starting depth leaving at least two changes, check
the growth bounds (2) of the
[[theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/_proof|proof]],
the formula for each error from the two offsets, and the
telescoping identity on the whole remaining list of pairs.
Check cancellation for changes $2,3$ and $3,2$ when the outer
residues agree. The full grid has 76,388 pairs, including
8,577 such cancellations. Quick mode has 360 pairs.

The last comparisons check the powers used for the polynomial
estimates, the strict upper bound for the integer multiple,
and the numerical inequality at $H=64$. The checks do not
reprove the potential, establish the polynomial construction,
or reach the length threshold in (a).
