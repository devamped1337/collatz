---
name: theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/evidence
desc: |
  Compare inverse lists and all their prefixes ending in
  one with forward paths. Expand reciprocal and product
  weights from exact first-visit trees.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/evidence

[[theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/_index|..]]

[[theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/evidence/main.py
~~~
or add `--quick`. Both modes use the repository tools and
exact integer and rational arithmetic and take a few seconds.

For $1\le n\le9$ and odd targets $y\le511$ compare the
complete lists of (2) against forward paths. Every such
start is at most $511\cdot2^{2n-1}/3^n$ by the affine
formula with positive shift. At each prefix ending in an
odd departure, check the remaining excess and maximum, the
product identity, and the affine class from $z\bmod9$.
This covers 232 lists and 883 prefixes. Quick mode uses
$n\le6$, $y\le127$, 42 lists, and 94 prefixes.

For all odd targets through 31 enumerate inverse paths of
length $t=0,\ldots,12$ excluding an earlier visit. For
final allowance $a=0,\ldots,4$ and product exponent zero
or one, check every initial height from zero through $t+a$.
Compare the direct weights with the reflected expansion in
[[theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/_proof|Section 1 of the proof]],
allowing $D_t=h-a$. Compute the integrated source by
canceling the even terms and counting actual odd predecessors,
excluding a predecessor equal to the target. The test covers
18,720 walk sums, or 5,040 with targets through 15 and times
through 8 in quick mode.

These checks use the exact finite identities, independent
of the asymptotic range of the class estimate. They do not
test the limits or exhibit an extra cycle or escaping path.
