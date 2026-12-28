---
name: theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/evidence
desc: |
  Compare direct heights with the cuts at the first
  tilted minimum and the prescribed odd return. Check
  the tilted weights, the two boundary conventions,
  and the shifted cumulative after cancellation.
tags: []
sources: []
created: 2026-12-26T23:09:15Z
updated: 2026-12-26T23:09:15Z
---

# theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/evidence

[[theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/_index|..]]

[[theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/evidence/main.py
```
or add `--quick`. The full run takes about two seconds,
the quick run less than a second. Use integers and
fractions throughout. Equation numbers refer to the
[[theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/_proof|proof]].

For $1\le x\le300$, $2\le m\le8$, find the earliest
minimum by comparing $2^i(T^ix)^{128}$ at odd sites.
The search stops once the time factor alone exceeds
the initial score. Compare the inverse expressions at
that site and at the prescribed return with direct
iteration of $U$. Check that the strict test at the
return is equivalent to reaching the minimum at or
after that return. Quick mode uses $x\le64$, $m\le5$.

For each $x,m$ test the retained-start criterion in
(8) and (23), including the boundary $X=x$,
$B=Q_m(x)-x$, $\alpha=1$. Also take $P=2m-1,2m,2m+1$
with $B=2^P/3^m$ and the following choices.

* For $X=236,301$ use $\alpha=1,1-B/X,1-B/(2X)$.
  Check both weight formulas (9) and (24) at each
  $x,m,P,X$ by taking $b=1-m/P$ and combining the
  powers of $2b$ before evaluation.
* For $X=B,B/2$ use $\alpha=0,3/5,1$.

The algebraic expression for the return is tested on
every start. The proof uses it with the strict test only
when the minimum is reached at or after the return.

For $1\le p\le12$, $1\le m\le p$, compare both
height sums at $2^{p-m}$ with the normalized terminal
values through $3^{-m}$ by forward iteration on
$1\le x\le2^p$. At each reduced fraction cancel the
two signs and shift any remaining positive mass by
one reduced cell. Check that the shifted sum equals
the smaller of the two height sums as in Section 13.
Quick mode uses $p\le7$.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Rectangle comparisons | 77,700 | 9,472 |
| Pairs with minimum before the return | 548 | 91 |
| Pairs with minimum at or after it | 1,552 | 165 |
| Retained boundary ties | 2,148 | 277 |
| Pairs of weight formulas | 12,600 | 1,536 |
| Forward starts over all dates | 8,190 | 254 |
| Cumulative cutoffs | 78 | 28 |

Both runs passed. These tests cover exact counts,
crossings, and weights on the indicated grids.
They do not check the limiting measures, the signs
outside these finite comparisons, or the range of
validity of the asymptotic estimates.
