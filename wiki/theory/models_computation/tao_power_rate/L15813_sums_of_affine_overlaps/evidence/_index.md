---
name: theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/evidence
desc: |
  Check the finite grouping of prefix pairs and the
  strict power inequalities by integer comparisons.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/evidence

[[theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/_index|..]]

[[theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

The full run tests prefix pairs through length six
and quick mode through length four. Both check the
divergence bounds at powers 57.19 and 9.99 exactly.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
