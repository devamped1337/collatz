---
name: theory/models_computation/tao_power_rate/L16098_joint_unit_winners/evidence
desc: |
  Enumerate every reverse suffix in the rank-four test.
  Check rational inequalities for the density argument and
  test alternating paths with shifted companions.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16098_joint_unit_winners/evidence

[[theory/models_computation/tao_power_rate/L16098_joint_unit_winners/_index|..]]

[[theory/models_computation/tao_power_rate/L16098_joint_unit_winners/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16098_joint_unit_winners/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16098_joint_unit_winners/evidence/main.py --quick
~~~

Allow a few seconds per mode. The [program](main.py) uses
Python integers, exact fractions, and the repository harness.
Both modes perform the entire enumeration of
[[theory/models_computation/tao_power_rate/L16098_joint_unit_winners/_proof|Section 3]].
They test the continuation counts by last gap at each depth,
each first return to rank four, and every surviving suffix
at depth 18. A final pair of twos stops a branch. All paths
use the strict final cap $131/27$. The program also checks
rank and label bounds through the doubling range, the two
tail estimates, and the strict growth and density margins by
integer powers and rational arithmetic.

Full mode additionally checks true alternating paths and
companions for $w+5=2^d u$ with $7\le d\le40$ and
$u=1,3,5,7$. It follows all complete alternating pairs
predicted by the valuation and each shifted companion with
relative label zero through two until its first gap above one.

The checks rely on the mathematical reduction to residue
classes. They do not establish that any surviving suffix
is realized. No instance of an infinite escape is tested.
