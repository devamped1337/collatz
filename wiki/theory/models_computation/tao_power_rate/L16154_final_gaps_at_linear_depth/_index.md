---
name: theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth
desc: |
  Place the boundary pair for the final gap test at the
  first observed odd index or at later linear depths.
  A first visit estimate in growing classes supplies many
  large signed sums under the rational Subspace Theorem.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1)."
id: L16154
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, two, and three. Use T(2v)=v, T(2v+1)=3v+2 on
  positive integers and binary logs. Put c=2-log 3,
  B=log X, r=floor(B/8), N=floor(2B/c), R(y)=3y+2^v_2(y),
  L_i(y)=floor(log R^i(y)), b_i=2+L_i-L_(i+1) and
  V_i=b_i(x)-b_i(x+1). Write h_i(y) for the date of the
  (i+1)st odd site u_i(y) from y, dates starting at zero.
  Set g(v)=(c-(2+c)v)/(1+c). Fix 1/8<=lambda<c/(2+c)
  and 0<epsilon<g(lambda). For every sufficiently large X
  and each integer r<=n<=lambda B, at least X^(g(n/B)-epsilon)
  integers X<=x<2X reach one from x and have all the following
  properties. Both h_n equal h=2n-2 and u_n(x)=u_n(x+1)+2.
  The minimum of 4(h-h_(n-j)(y))-7j over 1<=j<=n is zero
  for y=x and 13 for y=x+1. The sum of V_i V_(i+2) over
  r<=i<=N-3 is at least epsilon (3c-1)(1+c) N/8.
  At n=r the count exponent g(1/8)=(7c-2)/(8(1+c))
  before the epsilon loss exceeds 79/1000.
  [map: shortcut T and odd-return lift R]
status: proved
tier: 0
depends_on: [L14134, L16048]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/_proof|_proof]]: Balance the number of odd sites in a prescribed class
against the length of the return to that site. Use the
strict approach to one to control early cancellation.

[[theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/evidence/_index|evidence/]]: Enumerate one complete class in each of six intervals.
Check strict first visits and replay the two adjacent
paths through the end of the signed sum.

***

**The equality examples for the final gap threshold can
occur at the very first observed odd index with a signed
lag sum proportional to the full observation length.**

## Statement

Assume the finite-place rational Subspace Theorem at
infinity, two, and three. On positive integers take
$T(2v)=v$, $T(2v+1)=3v+2$. Count sites with multiplicity
from date zero. Let $u_i(y)$ be the $(i+1)$st odd site
on the path from $y$ and $h_i(y)$ its date.

Use binary logarithms and put
$$
 \begin{aligned}
 c&=2-\log 3,\qquad B=\log X,\qquad
 r=\lfloor B/8\rfloor,\qquad N=\lfloor 2B/c\rfloor,\\
 R(y)&=3y+2^{v_2(y)},\qquad L_i(y)=\lfloor\log R^i(y)\rfloor,\\
 b_i(y)&=2+L_i(y)-L_{i+1}(y),\qquad V_i=b_i(x)-b_i(x+1),\\
 g(v)&=\frac{c-(2+c)v}{1+c}.
 \end{aligned}
$$
Here $v_2$ is the exponent of two. Fix
$$
     1/8\le\lambda<c/(2+c),\qquad 0<\epsilon<g(\lambda).
$$
For every sufficiently large $X$ and each integer
$r\le n\le\lambda B$, at least $X^{g(n/B)-\epsilon}$
integers $x\in[X,2X)$ reach one and satisfy
$$
 \begin{aligned}
 h_n(x)=h_n(x+1)&=h=2n-2,\qquad u_n(x)=u_n(x+1)+2,\\
 \min_{1\le j\le n}\big(4(h-h_{n-j}(x))-7j\big)&=0,\\
 \min_{1\le j\le n}\big(4(h-h_{n-j}(x+1))-7j\big)&=13,\\
 \sum_{i=r}^{N-3}V_iV_{i+2}
       &\ge \frac{\epsilon(3c-1)(1+c)}8 N .
 \end{aligned}                                                 \tag{1}
$$
At $n=r$ one may use $g(1/8)=(7c-2)/(8(1+c))>79/1000$
in the count before subtracting $\epsilon$.

## What it says

At the date of comparison the endpoints are distinct
despite both averages of the last $j$ return gaps being
at least $7/4$ for every $j$. The proof chooses one long
return from the larger endpoint. Its length leaves time
for the first row to reach one while the second still has
a long sequence of large odd sites.

## What it does not give

The starts can depend on $n$. The argument gives no
optimality claim for $g$, no decision on the eventual
visit of $x+1$, and no estimate of the mean signed sum
over the octave.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/_index|L16048]]
gives two words at every depth $n\ge28$. Its elementary
octave count with a large signed sum uses
$n\le(\log_3 B)/2$. The present count reaches $n=r$ and
beyond by prescribing a class with ternary modulus
exponential in $n$ for the site after one long return.
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487]]
studies limiting statistics of neighboring lengths.
Here the restriction on the two final gap patterns is
imposed before counting.

**Scope of comparison.** The comparison covered the local
ledger and claims on length differences, neighboring
paths, and first visits in residue classes. No outside
priority is claimed.

## Standing

Author-recorded, tier 0. A working argument supplied the
choice of one long gap at $n=r$ with the next odd site
on scale $X^{1/4}$. The card author (GPT-6) derived the
argument with a variable scale, the range of depths, and
the tradeoff between the count and the signed sum. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/_index|L16048]]
supplies the words and the integer lift.
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
supplies strict first visits to one in a class modulo
$2\cdot 3^{n+1}$. Its comparison of classes uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]]
in fixed dimension $d\ge2$ at infinity, two, and three.
Its hypothesis is that at each place the $d$ rational
linear forms are independent. For every $\eta>0$, rational
nonzero vectors with
$$
     \prod_{v\in\{\infty,2,3\}}
       \frac{\prod_{j=1}^d |L_{v,j}(w)|_v}{\|w\|_v^d}
        \le H(w)^{-d-\eta}
$$
lie in a finite union of proper rational subspaces. Use
the maximum norm at each place, $|p|_p=1/p$, and
$H(w)=\prod_v\|w\|_v$ over all places. The library
checked this statement as recalled by Evertse and
Ferretti in Section 1.1, equation (1.1).
Neither input proof is repeated.

## How to verify

In the [proof](_proof.md) compare the logarithm of the
modulus with that of the intermediate site. Check how
the same choice of scale affects the count and the
difference in arrival indices. The
[[theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/evidence/_index|finite checks]]
enumerate candidate classes, test the strict visits,
and follow both integer paths.

## Roadmap

The count is conditional on the arithmetic input.
It leaves the attainable range of depths beyond this
construction undetermined.
