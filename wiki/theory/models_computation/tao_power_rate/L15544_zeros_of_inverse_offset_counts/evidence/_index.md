---
name: theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/evidence
desc: |
  Compare ceiling sums with counting all ordinary targets.
  Recompute the largest integer zeros and the failure of
  persistence at eleven.
tags: []
sources: []
created: 2026-12-26T11:37:39Z
updated: 2026-12-26T11:45:48Z
---

# theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/evidence

[[theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/_index|..]]

[[theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/evidence/main.py
```
or add `--quick`. The full run takes about a second and
the quick run less than a second. Only integers and rational
fractions are used.

For each $n$ through five, or three in quick mode, set
$b=36\cdot2^n$. Check every integer $5\le u\le b$, and
also $2b$. This covers every possible integer zero by
[[theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/_index|L15544 (1)]].
The crossing calculation includes $u=73/2$ as well.

Both calculations use the offset recursion of
[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof|L15542, §1]].
At depth $k$ the common denominator $2^{k(k+7)/2}$ suffices
since a gap with $i$ edges remaining is at most $i+3$ on
a maximizing path. One calculation sums ceilings over a
single list. The other takes **all** units $y$ through
$2b((3/2)^k-1)$ for $k=n,n+1$ and sorts their ratios
$y/M_k(y)$. A site enters at parameters strictly greater
than its ratio. For (2) exclude one and compare with
$u^n/(u^n-(u-1)^n)\le u$. Thus exact ties are tested on
the appropriate side.

The program checks the lower bound in (1), the linear
restriction in (3), and closure, small-unit images, and
arrival at one for the finite sets at the integer zeros of
$K_n$. It checks the two columns of maxima on the card
and the sets at $u=11$. The table and these sets are
finite counterexamples to monotonicity and persistence.
The checks give no example of an extra cycle or escape
and no evidence for a bound at untested depths.
