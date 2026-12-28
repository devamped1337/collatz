---
name: theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/evidence
desc: |
  Check trit entropy increments, conditional permutations
  and reconstruction from polynomial values.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/evidence

[[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|..]]

[[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes compare integers and check reconstruction.
Full mode goes through nine gaps and eleven digits for
the polynomial tests. Quick mode reduces both depths.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
