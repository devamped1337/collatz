---
name: theory/g0_cycles/L15822_inverse_distances_over_all_rotations/evidence
desc: |
  Check the rounding inequalities, overlap identity,
  alignment drift and averaging across the seam.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15822_inverse_distances_over_all_rotations/evidence

[[theory/g0_cycles/L15822_inverse_distances_over_all_rotations/_index|..]]

[[theory/g0_cycles/L15822_inverse_distances_over_all_rotations/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15822_inverse_distances_over_all_rotations/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Full mode takes every binary word through ten letters
with all balls about it, and all nonempty subsets of
its rotations indexed by distinct shifts through
length seven. Quick mode takes lengths seven and five
respectively. Both include a perturbed word with a
nonconstant rounded word and a repeated-shift example.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
