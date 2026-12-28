---
name: theory/g0_cycles/L15611_edit_costs_at_typical_periods/evidence
desc: |
  Check two transposition schedules for coprime pairs and a range of
  offsets.
tags: []
sources: []
created: 2026-12-26T22:59:40Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15611_edit_costs_at_typical_periods/evidence

[[theory/g0_cycles/L15611_edit_costs_at_typical_periods/_index|..]]

[[theory/g0_cycles/L15611_edit_costs_at_typical_periods/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15611_edit_costs_at_typical_periods/evidence/main.py
```
Add `--quick` for the smaller sample. Both modes use exact integers
and rational numbers. Allow a few seconds.

For $420$ copies of each of $01,101,0011,1110$ use seven factor
pairs and all allowed integer offsets in the middle third of their
common block. Quick mode takes just $01$. Verify least period, the
sum of the two changes to the returning point, the common divisor
and reduced denominator bounds, and the exact edit distance by
dynamic programming. Follow the orbit to identify its least state
and check that placements give distinct cycles.
Each comparison word gives 85 distinct cycles.

These checks test finite steps in
[[theory/g0_cycles/L15611_edit_costs_at_typical_periods/_proof|the proof]].
The sample does not establish the divisor estimates or a resolution
threshold.
