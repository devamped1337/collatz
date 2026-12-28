---
name: theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/evidence
desc: |
  Compare labelled assignments to type counts, test a scalar
  lower bound and check exact averaged gaps on rational grids.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/evidence

[[theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/_index|..]]

[[theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

The two modes solve three-outcome problems with up to
three inputs of each type in full mode or two in quick
mode. The program checks equality for equal weights and
exhibits strict loss when the budgets matter. It verifies
lattice mixtures and gap integrals for explicit rational
approximations. The irrational criterion is analytical.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
