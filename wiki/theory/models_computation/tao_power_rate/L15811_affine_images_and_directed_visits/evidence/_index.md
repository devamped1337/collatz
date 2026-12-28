---
name: theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/evidence
desc: |
  Check the letter maps, prescribed cuts, weights and
  duration formula for directed visits.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/evidence

[[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|..]]

[[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes use exact fractions and verify the forward
parities from signed odd sites. The full run enumerates
word pairs through length six and tests the sharp visit
bound at depth five. Quick mode uses four and three,
respectively. Both include the visit from three to five.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
