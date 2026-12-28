---
name: theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/evidence
desc: |
  Compare ladder words on full ternary classes and
  multiword inverse sums with direct forward paths.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/evidence

[[theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/_index|..]]

[[theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/evidence/main.py
~~~

Both modes use the repository tools with exact integer and
rational arithmetic and take a few seconds or less.

Check descent through $16$ and all $28$ words of lengths
through ten, or the four through six with `--quick`.
Invert each word over two full ternary periods and replay
the corresponding forward parities. For a length limit of
five, check that the two-step mean over $729$ target
representatives is $121/256$.

Compare the untested sum of
[[theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/_index|the two kernels in (1)]]
with a direct scan of the source interval allowed by
$x\le y2^{at}$, using all words of length at most five
and $n=7,8,9,10$ (only eight in quick mode).
For each source and total duration compare the exact weight
from inverse expansion with that obtained by successive
forward minima. The eight-word test includes two different
exits of $27$, at dates $16$ and $18$.

These products have a smaller length cutoff than (4).
They test finite steps in the [proof](../_proof.md), not
the limits or the existence of a nonzero fixed measure.
