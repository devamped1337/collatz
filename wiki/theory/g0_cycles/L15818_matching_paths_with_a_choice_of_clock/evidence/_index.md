---
name: theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/evidence
desc: |
  Test the two gain formulas, residuals, clock identities
  and independence in the two directions.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/evidence

[[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|..]]

[[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes use exact rational identities and reductions
modulo 101. Full mode uses 240 trials on spaces of
relations and quick mode uses 40. The trials have a
fixed seed.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
