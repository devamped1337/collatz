---
name: theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/evidence
desc: |
  Check signed centered residues, isolated marks at late
  positions, and both endpoints of each interval cost inequality
  by exact rational arithmetic.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/evidence

[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_index|..]]

[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/evidence/main.py
```

The run takes about a second or less in either mode. Add
`--quick` to shorten the grid. Both use integers and exact
fractions.

Use $q=n/3^b$ in lowest terms with $0<|n|\le96$ and $0\le b\le10$,
or $0<|n|\le16$ and $0\le b\le4$ in quick mode. These give $1472$
and $120$ distinct shifts respectively. Compare the centered
modular residues with ordinary nearest-integer rounding once
$3^i q$ is integral. Check the digit bounds and reconstruct $q$
from the finite sum in [[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_proof|the proof]].
Both signs of a half residue round to $-1/2$ as a centered
remainder. At $q=-2/3$ the expansion ends after the digit $-2$.
Check both signs of $4^i/3^{i+1}$ for an isolated digit at $i$
through position $30$ or $12$, and the three digits of one.

For each $3\le j\le7$ check the endpoints $F=j,7$ of (7) in
[the interval argument](../active_windows.md). The test uses
two squarings with a sign check and the stated upper bound
when $j=3$. This finite step uses no floating-point approximation.
The runs do not test the probability estimates, packing hypothesis,
or asymptotic length.
