---
name: theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/evidence
desc: |
  Check least odd representatives against descent and compare
  each odd root count with a signed sum of reflected counts.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/evidence

[[theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/_index|..]]

[[theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/evidence/main.py
~~~
or add `--quick`. Both modes use the repository tools and
integer arithmetic and take a few seconds or less.

Enumerate all words for $1\le m\le8$ and compare the
reconstructed start at each least odd representative with
direct descent. Check the Catalan number at each depth.
For all odd $v\le511$ compare the word count in the class
of $v$ with the exact generation under $P$. This covers
2,055 words and 2,048 depth and root pairs. Quick mode
uses $m\le5$ and $v\le63$, 64 words and 160 pairs.

For the same pairs multiply
[[theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/_proof|the signed identity (5)]]
at $v$ by $4^m v/m$. Compare $3^m b_m(v)$ with the Catalan
number plus the signed sum over shortcut paths, using the
integer reflected counts. For both scans the maximum start
needed is $v(4/3)^m$, since $D_k\ge0$ and $k\le2m$ imply
$x\le v2^k/3^{J_k}\le v(4/3)^m$.

The checks do not test the limiting statements or supply
any escaping path.
