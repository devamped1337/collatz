---
name: theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/evidence
desc: |
  Test finite gap classes, sums and products, polynomial
  specialization and covers of roots.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/evidence

[[theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/_index|..]]

[[theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes compare binary and gap enumerations with
integer arithmetic. Full mode takes up to eight gaps.
Quick mode takes up to six.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
