---
name: theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/evidence
desc: |
  Test the grid and its exact and inexact agreements,
  congruences, nearby units and nonunit multipliers.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/evidence

[[theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/_index|..]]

[[theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Full mode enumerates binary words through length ten
and quick mode through seven. The longer examples
include zero displacement. The congruence with right
side equal to the common divisor is checked through
modulus 100 in full mode and 50 in quick mode.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
