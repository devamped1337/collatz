---
name: theory/g0_cycles/L15819_separate_references_for_marked_intervals/evidence
desc: |
  Test periodic reference states, rotated carries and
  normalization at both ends of each mark.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15819_separate_references_for_marked_intervals/evidence

[[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index|..]]

[[theory/g0_cycles/L15819_separate_references_for_marked_intervals/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15819_separate_references_for_marked_intervals/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

All binary periods through nine steps in full mode and
six steps in quick mode are tested at every phase.
Both modes include partial pair steps, prescribed
affine branches and examples of each sign.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
