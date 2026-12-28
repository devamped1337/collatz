---
name: theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/evidence
desc: |
  Test the predecessor projection, periodic shifts, moments
  of independent phases, the determinant comparison and
  endpoint estimates for the minimum on an orbit.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/evidence

[[theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/_index|..]]

[[theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take a few seconds or less. Pass
`--quick` for the smaller tests.

Full mode tests 4372 choices of signed vector and phase
at the predecessor projection. It checks periodic shifts
of periods one, two and three, positive shifts from three
to 120, two ranges of the projection, rational instances
of the determinant comparison and phase moments through
order sixteen. It checks both boundary configurations
of a proper string of sites on a cycle.
Quick mode uses fewer shifts, vectors and moments. The
moment check computes sums of squares of multinomial
coefficients by integer recurrence.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
