---
name: theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/evidence
desc: |
  Compare translated families with direct iteration, test
  a common endpoint, and check the dense block bound.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/evidence

[[theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/_index|..]]

[[theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/evidence/main.py
~~~
or add `--quick`. Both modes take a few seconds or less using
integer arithmetic, the standard library, and the repository
evidence helpers.

Use $1\le L\le3$, or through two in quick mode, with
$n=1,5,5161$, $j=5L+4,5L+13$, and $B=6,256$.
Every positive start visiting one by $L$ is at most $2^L$
since $T(x)\ge x/2$. Generate all such starts and the
entire list in [[theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/_index|the statement (4)]].
Compare each preliminary endpoint and adjusted count with
direct iteration. Check inclusion in the larger translated
family, then compare the classes of that family with
those found from a positive residue representative.
One of the 36 families agrees, or one of 24 in quick mode.
For $L=1,j=9,n=5161$ the 30 rows $3^{7+e}n+c$,
$0\le e\le5$, $|c|\le2$ already give the same site 263
and count $e+J_{128}=71$ at date 128.

For block lengths $l=4,\ldots,10$, or four in quick mode,
use $H=l^3$ and all disagreement totals from $6l$ to $H$.
After filling the omitted slots first, test the smallest
possible maximum count of a full block and the earliest
possible midpoint against the bounds in the
[[theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/_proof|proof of (3)]].
These finite checks do not test limits, an example of a
miss, or the infinite labels of the two centers.
