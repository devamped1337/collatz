---
name: theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/evidence
desc: |
  Compare forward and inverse visits, check prefix lifts,
  and follow the signed remainder in a delayed class.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/evidence

[[theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/_index|..]]

[[theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/evidence/main.py
```
or add `--quick`. Allow a few seconds with Python integers
and the shared evidence tools.

For [[theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/_index|L16103]]
take $y=1,4,5,7$ and depth $H=11$ (quick 8). Enumerate
all starts in $[1,2^H y]$ directly and all inverse paths
of that depth. Compare the sets with their odd counts and
first and strict flags. Check period subtraction at one,
the offset bound on strict paths, and affine lifts and
offset splitting at $(j,q)=(0,5),(3,9),(4,35)$. There
are 118 visits, 100 first and 98 strict (quick 49, 41, 39).

For the two signed identities in Section 10 use
$(n,a,b,t)=(16,6,14,20)$ and the least odd
$m\ge5\cdot3^a$ with $2^t m\equiv1\bmod3^a$.
Use all nine pairs $v=0,1,2$ and $w=0,1,4$ and the
first 1,024 integers $z>2^n$ (quick 256). Check the
initial decomposition whenever $J_b\ge a$. In the 7,407
negative cases out of 7,446 decompositions (quick 1,863
of 1,875) check the additional odd count, the endpoint
and the bound on the signed term.

These finite checks do not establish the analytic inputs,
the convergence rates or the size of the exceptional set.
