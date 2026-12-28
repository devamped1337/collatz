---
name: theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/evidence
desc: |
  Test the degree weights, translated kernels, coefficient
  outputs and the factorial cost of testing a neighborhood.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/evidence

[[theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/_index|..]]

[[theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take a few seconds or less. Pass
`--quick` for the smaller tests.

Full mode checks multivariable lower sets, translations,
outputs for quadratic polynomials in two variables, and
neighborhoods over small composite as well as prime moduli.
Quick mode reduces the lists and the range of moduli. Both
test strict inclusion for the neighborhood comparison.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
