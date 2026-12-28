---
name: theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/evidence
desc: |
  Check a common rotation on finite lists and compare
  two counts of covered entries. Unfold finite histograms
  using signed clocks.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/evidence

[[theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/_index|..]]

[[theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/evidence/main.py|main.py]]: ...

***

From the repository root run either command with the
shared Python tools. The full check takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/evidence/main.py --quick
~~~

These check finite identities from
[[theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/_proof|the proof]].
They give no estimate for the limiting laws.

## Visits

Use $N=8$ or $6$ in quick mode. Compute first visits by
$5N$ to $1,2,3,5,7,10$ and by $6N$ to one. Compare the
product and endpoint formulas for each mark. The same
start on the second list witnesses exact coverage after
the suffix rotation, including the lap when a start
reaches one before two.

| Target | Quick visitors | Full visitors |
| --- | ---: | ---: |
| 1 | 56 | 186 |
| 2 | 56 | 186 |
| 3 | 5 | 7 |
| 5 | 47 | 166 |
| 7 | 11 | 39 |
| 10 | 41 | 159 |

Retain at most the first 14 and 9 entries respectively.
For multiplicative tolerances one and $101/100$ compare
the closed interval sweep with direct testing at each
circular left endpoint. Merging the intervals for each
entry before sweeping prevents repeated witnesses from
inflating its count. A separate example requires a single
witness to serve two entries.

## Clocks

On circles of integer sizes three through 33 (quick mode
through nine), use starts one through the circle size.
At first hits of $1,5,7$ through date 40 move each occupied
index by minus the excess of even over odd departures.
For every origin sum the histogram at translates $j$
with weight $j$ on $[-6,6]$. Independently unfold on
the original indices, summing shifts $i$ from $-46$
through $46$ and testing $i-M$ against the same window.
The clock bound makes this range sufficient.
