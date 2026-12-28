---
name: theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/evidence
desc: |
  Compare forward counts with inverse lists and both
  signed sums at finite cutoffs. Check the recursion,
  the count for two gaps, and the primitive character
  identity using exact arithmetic.
tags: []
sources: []
created: 2026-12-26T23:09:15Z
updated: 2026-12-26T23:09:15Z
---

# theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/evidence

[[theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/_index|..]]

[[theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.

The tests use integers and rational numbers. The equation
numbers below refer to the
[[theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/_proof|proof]].
Take $1\le p\le8$ and grid depth $m=5$. In quick mode
use $1\le p\le6$ and $m=3$.

At every date iterate all $1\le x\le2^p$ forward. For
$1\le j\le p$ and every $1\le n<3^j$ prime to three,
compare the two starting parities at $n/3^j$ with exact
and smaller costs by inverse lists. Check the rank lower
bound (4) and the total $\binom{p-1}{j-1}$ of exact
cost lists over $n$. Test (20) between successive dates
by comparing the jumps on both halves, including the
initial value at zero.

Evaluate $0\le F_p(t)\le S_p(t)$ at every grid point
$t=n/3^m$, including both endpoints. Check equality
when no positive atom has denominator at most the
reduced denominator of $t$. At $p=2$ check the strict
difference at $1/3$. For each reduced interior cutoff
of depth three through $m$, test the two residues in
(21) over $1\le h\le18$.

For (11) use $d=1,2$ and every unit input modulo
$3^{d+2}$. Run each gap over a full period
$1,\ldots,2\cdot3^{d+1}$. For each unit output modulo
$3^d$ and each residue of total cost, check that the
pair occurs once. For (9) test all primitive character
pairs at depths $d,d+1$ for $d=2,3$. Express the squared
absolute value of the unnormalized sum in powers of a
primitive $2\cdot3^d$-th root of unity. Subtract
$3\varphi(3^d)/2$ and reduce modulo $X^{2t}-X^t+1$
where $t=3^{d-1}$. Check that the remainder is zero.
Quick mode uses only the first $d$ in each test.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Forward starts over all dates | 510 | 126 |
| Inverse targets with date and depth | 9,832 | 1,086 |
| Signed cutoffs with date | 1,952 | 168 |
| Reduced cutoffs for (21) | 234 | 18 |
| Two-gap period squares | 72 | 18 |
| Primitive character pairs | 480 | 48 |

Both runs passed. The finite comparisons test the
identities and the behavior of the two signed sums at
small dates. They give no bound on the asymptotic
constants or on the sign at untested cutoffs.
