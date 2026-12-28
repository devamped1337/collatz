---
name: theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/evidence
desc: |
  Test entropy constants, digit coding and odd powers with
  exact rational bounds and finite orbit segments.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/evidence

[[theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/_index|..]]

[[theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes enclose logarithms by rationals. Full mode
checks 512 trajectory segments and 31860 pairs of odd
inputs with exponents, as well as two examples with few
products. Quick mode reduces the two sample ranges.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
