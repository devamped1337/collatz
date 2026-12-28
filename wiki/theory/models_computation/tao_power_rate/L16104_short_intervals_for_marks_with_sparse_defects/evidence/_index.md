---
name: theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/evidence
desc: |
  Check the exponents by rational bounds, compare pair classes
  with direct matches, and enumerate strict and failed arrivals.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/evidence

[[theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/_index|..]]

[[theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/evidence/main.py
```
or add `--quick`. Allow a few seconds for Python integer
and rational arithmetic with the shared evidence tools.

For [[theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/_index|L16104]]
bracket $\log_2 3$ by integer powers and check the exponent
margins for the group count, gap, diagonal, distinct frequencies,
and smooth majorant. For each depth through ten compare
all equal-state and equal-count pairs in three binary periods
with lifts from the first period, checking the gap bound.

At targets $20,21,22,25,29,32$ enumerate strict paths of
tilt $1/16$ through depth eight backwards and by direct
first hits from all starts up to the target times $2^8$.
Check the offset bound and classify nonmembers with successor
entering strictly in fewer than eight steps. Quick mode uses
seven bits for pairs and six steps for arrivals. The full
counts are 7,119 pairs, 176 hits, and five failed comparisons.
Quick mode gives 432, 94, and five. These checks have no
bearing on the value of the limiting rotation exponent and
do not establish the uniform analytic estimates.
