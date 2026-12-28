---
name: theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/evidence
desc: |
  Check arithmetic and iteration margins, rotation
  spacing and mixed equalities with integer and rational
  computations.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/evidence

[[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|..]]

[[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Full mode checks Laurent coefficients at four odd
indices, rotation spacing on 207 positive offsets and
mixed counts at 24 targets. Quick mode uses two indices
and smaller ranges. The bounds for the iteration and
the sublevel estimates use exact comparisons.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
