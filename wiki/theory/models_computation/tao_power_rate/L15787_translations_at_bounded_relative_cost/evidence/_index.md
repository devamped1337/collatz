---
name: theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/evidence
desc: |
  Compare two greedy orders with all bases in the plane.
  Check the translation remaining after a fixed prefix,
  then count the exact gap distributions on lifted words.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/evidence

[[theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/_index|..]]

[[theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
Allow a few seconds for the full test.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/evidence/main.py --quick
~~~

The checks use integer arithmetic for steps of the
[[theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/_proof|proof]].
They do not test the Subspace Theorem, the asymptotic cost
or the limits of the counts.

## Two basis orders

Take every ordered list of length five (quick mode three)
from zero and four distinct directions of linear forms in
the rational plane. A set has rank equal to the number of
different nonzero directions capped at two. For positions
$j$ starting at one use $e_j=j(j+3)/2$ and length $j$.
These intervals are disjoint. Compare the costs of the two
greedy orders in (9) with the least and greatest costs by
enumerating bases. Compute the rank integral independently
on each unit interval. For every skipped nonzero restriction
check that the integrand is positive throughout its interval,
apart from endpoints.

For length $l$ there are $5^l$ lists. One has rank zero,
$4(2^l-1)$ have rank one and the rest have rank two.
Subtracting the sum of ranks from $4l5^{l-1}$ counts all
skipped nonzero forms in the increasing order.

## Restart after a common prefix

Take $n=10$, $b=n/2$, tail length $t=4$ (quick mode
$n=6$, $b=3$, $t=2$). For $0\le S\le3$, $d=n-S$ take every
$2^S\le k<2^{S+1}$ prime to six, giving respectively
one, zero, two and two choices. Check the height shell
and lift $2^dk/3^b$ modulo $2^{d+t}$. Use every residue
of the base input at this precision.

After $d$ steps check equal counts $P$ and endpoint shift
$k3^{P-b}$ modulo $2^t$, including negative exponents.
Compare the resulting joint counts of $P$ and the signed
final gap with a fresh enumeration on all $t$-bit inputs
translated by that shift, weighted by $\binom dP$. This
tests the conditional law used in sections 1 and 8.

| Coverage | Quick | Full |
| --- | ---: | ---: |
| Ordered lists | 125 | 3,125 |
| Skipped nonzero restrictions | 80 | 6,376 |
| Lifted input and shift pairs | 448 | 28,672 |
