---
name: theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/evidence
desc: |
  Enumerate fair prefixes to check the two branch comparisons,
  threshold distances, and conditional binomial projections.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/evidence

[[theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/_index|..]]

[[theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/evidence/main.py
```

Both modes take about a second. The code uses the repository
tools, Python integers, and exact binomial coefficients.
At each depth 4 through 10, or through 6 with `--quick`,
enumerate all fair prefixes. Check the common parity formula
and the two-branch inequality of
[[theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/_proof|Section 2]] before passing to limits.
Use the polynomial $1-2e(2t)+e(3t)$, and both signs
$b=\pm1$ for (10). In the latter check that the contribution
from the zero class modulo four equals the shorter energy
after adjusting for its probability.

For shifts $0,1,2$ with coefficients $1,-3,2$, take
$u$ shared low bits followed by $n$ more bits. Full mode
uses $(u,n)=(3,2),(4,2),(5,4),(6,5)$ and quick mode
uses $(3,2),(5,2)$. Test the threshold identity and
conditional means for further translations $0,2^u,2^{u+1}$,
and the projection bound with weights proportional to
$2,1,3$. Count the prefixes already in one class and test
vanishing on every extension of those prefixes.

These checks cover finite steps of the proof. They do
not establish the limiting spectrum, the bounds on arcs,
the bit-flip correlation of actual marks, or the survival
and weak-limit estimates.
