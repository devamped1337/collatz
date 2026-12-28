---
name: theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/evidence
desc: |
  Checks exactly the average of count differences over all pairs
  of residues, its lower bound, and the growth of the fair means
  with the date, for 3x+1 and 3x-1. On 3x-1 it checks that
  coalesced starts have equal cycle labels. Printed window
  proportions on that map are observations and prove nothing.
tags: []
sources: []
created: 2026-12-24T10:36:37Z
updated: 2026-12-24T10:36:56Z
---

# theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/evidence

[[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/_index|..]]

[[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/evidence/main.py
~~~

Allow one minute. With `--quick` the tables are shorter and the run
takes a few seconds. The program uses integers only and no random
numbers.

**The average over shifts.** For each $m\le9$ the program sums
$|J_m(u+k)-J_m(u)|$ over all $u,k$ modulo $2^m$ and compares the sum
with $m\binom{2m}m$. This is (2) of the
[[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/_proof|proof]].
It checks $4m\binom{2m}m^2\ge16^m$ for $m\le400$; the proof has this
for every $m$. For each shift $k\le32$ it checks that the mean over $u$
does not decrease in $m\le12$. The first and third checks are made for
$3x+1$ and for $3x-1$.

**The control map $3x-1$.** This map has the cycles through 1, 5 and 17
and so has nonconstant invariants. The program labels each start by the
cycle that its complete trajectory reaches. It checks that two starts
$n,n+i$ with $i<32$ that have coalesced by date 40 have equal labels,
the fact by which only pairs that never coalesce count in (b).

**The printed numbers.** For windows of $K=4,8,\ldots,64$ on the
control map the program prints the mean proportion of the shifts
$1\le i<K$ with unequal labels, and this number times
$\sqrt{\log_2X/\log_2K}$. The theorem is not proved for that map, the
scale is one finite $X$, and no check reads these numbers.

The asymptotic clauses are not tested by the program.
