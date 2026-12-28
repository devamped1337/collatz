---
name: theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/evidence
desc: |
  Check separated changes, denominator intersections, edit witnesses
  and eight distinct placements per case.
tags: []
sources: []
created: 2026-12-26T22:59:40Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/evidence

[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/_index|..]]

[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/evidence/main.py
```
Add `--quick` for the smaller sample. Both modes use exact integers
and rational numbers. Allow a few seconds.

Use $u=3$, $v=2$ and $j=2,3,4,5$ for $01,110,0011$. Quick mode uses
$j=2$. Vary three positions by one copy to obtain eight choices.
Compare the returning point with the sum of changes on the two
schedules, check denominator bounds and recover the number and
positions of the edits from mismatches. Compute cyclic distance by
dynamic programming. Verify the least period and compare cycles by
their least states.

These checks test finite steps in
[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/_proof|the proof]].
This does not test the frequency of suitable factor pairs or the
upper exponent.
