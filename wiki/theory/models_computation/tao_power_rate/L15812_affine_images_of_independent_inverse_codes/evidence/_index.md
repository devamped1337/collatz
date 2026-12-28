---
name: theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/evidence
desc: |
  Test the conditional parity bias, output residues, late
  changes of letters and product weights.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/evidence

[[theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/_index|..]]

[[theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

The input biases in the conditional test are two thirds
and four fifths. Full mode uses six bits for each input
and quick mode uses four. The rank tests enumerate
heights and residues of two pivot columns. The
rectangular test uses three inputs in full mode and
two in quick mode. Both check padding of gap words.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
