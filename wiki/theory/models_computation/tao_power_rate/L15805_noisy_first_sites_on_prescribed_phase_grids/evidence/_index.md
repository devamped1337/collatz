---
name: theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/evidence
desc: |
  Check the count transitions, column moments, delay
  bands and recovery of a word from a noisy report.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/evidence

[[theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/_index|..]]

[[theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Full mode tests lengths 40, 80 and 160 and six first
entries. Quick mode tests length 40 and three entries.
Both modes enumerate short continuations, check four
delays with all real errors of magnitude at most eight
in the examples and test boundary and off-grid cases.
They do not establish asymptotic modulus selection.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
