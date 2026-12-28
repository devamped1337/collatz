---
name: theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/evidence
desc: |
  Check duration lists, derivative bounds for lifts,
  tangent maps and averages of translated overlaps.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/evidence

[[theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/_index|..]]

[[theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Full mode averages truncated weights up to depth six
and tests the tangent reductions up to depth twelve.
Quick mode uses four and eight. Both use integer
geometric weights at bias two thirds for the averages.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
