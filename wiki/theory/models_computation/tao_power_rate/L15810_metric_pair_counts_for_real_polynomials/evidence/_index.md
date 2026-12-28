---
name: theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/evidence
desc: |
  Check rounding, reciprocal gaps, parallel labels,
  coefficient intervals and the strict cutoff for
  small frequencies.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/evidence

[[theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/_index|..]]

[[theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Quick mode uses two paths of length 12, two label
blocks and dyadic sizes through two. Full mode uses
four paths of length 24, five blocks and sizes through
eight. Both check the exponent margins and the cutoff
at equality and on either side.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
