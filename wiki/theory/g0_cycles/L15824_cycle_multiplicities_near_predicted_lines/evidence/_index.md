---
name: theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/evidence
desc: |
  Check line labels, bounds on the number of failing
  lattice points, multiplicities and common offsets.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/evidence

[[theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/_index|..]]

[[theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes use exact integer powers to compare log
forms. Test intervals through length twenty in full
mode and eight in quick mode. Test four lower
approximants and an example where translating the
interval changes the predicted line. The test pairs
and assigned weights need not arise from cycles.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
