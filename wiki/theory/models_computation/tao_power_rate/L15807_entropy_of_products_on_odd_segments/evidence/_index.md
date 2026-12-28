---
name: theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/evidence
desc: |
  Check the rational derivatives, rank estimates, return
  gaps and choices of orientation by finite enumeration.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/evidence

[[theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/_index|..]]

[[theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes check derivatives for 168 powers and
orientations. Full mode tests 960 flips and 1506
selections on odd segments. Quick mode uses smaller
sets. The examples with signed powers use exact fractions.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
