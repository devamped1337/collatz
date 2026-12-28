---
name: theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/evidence
desc: |
  Replay synchronized paths at integer shifts and compare the
  residual maps of two explicit affine images in both directions.
tags: []
sources: []
created: 2026-12-26T11:46:42Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/evidence

[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_index|..]]

[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less
using the repository tools, integers, and exact fractions.

For every $0\le e\le8$ and $|c|\le128$ with $2^e+c$ odd,
the program constructs a low-bit choice at each stage of
[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_proof|Section 3 of the proof]].
It recomputes both paths, lifts the inputs, and checks the
odd cuts, endpoint, and two affine coefficients. The full
grid has 1,153 cases. The quick limits are four and 32
with 161 cases. The program fails if a path exceeds 1,000
steps in this sample.

For $\phi=F_1$ and $\phi=F_2 F_1^{-1}$ the second prefix
has length two and the first has length $2+v_3(\phi')$.
Use all gaps from one to five, or one to three in quick
mode. The program checks the parity of every integral
residual translation after ordering by binary exponent
and tests the identity matches. The two families require
prepending a one and increasing the first gap by one,
respectively.

These are finite checks of path and prefix identities.
They do not establish a uniform duration bound, rationality
of coefficients at positive overlap, or singularity.
