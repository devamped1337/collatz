---
name: theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/evidence
desc: |
  Enumerate primitive words, returning points and rotation classes
  through length twelve.
tags: []
sources: []
created: 2026-12-26T22:58:47Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/evidence

[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|..]]

[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/evidence/main.py
```
Add `--quick` for the smaller sample. Both modes use exact integers
and rational numbers. Allow a second.

For each length from two through twelve, or through seven in quick
mode, compute all primitive words and their exact returning points.
Test the first parity and the denominator under one rotation.
Compare the number of distinct states with the length times the
number of distinct least rotations.

These checks test finite steps in
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_proof|the proof]].
This tests the normalization by the orbit length. It does not count
regular origins or prove the asymptotic bound.
