---
name: theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit
desc: |
  At every fixed unit target above one the deficit in twice
  the optimal duration has lower limit at least 1/672 after
  division by the squared binary logarithm of the depth.
  An elementary interval bound also allows the starting depth
  and target to vary. The linear deficit remains undecided.
tags: []
sources: []
id: L15979
statement: |
  Let U_6 be the positive integers coprime to six. For x in U_6
  set g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x), H_i(x)=sum_(0<=t<i) g(S^t x).
  For each y in U_6 above one and integer i>=0 let z_i minimize
  x 2^(-H_i(x)) over x in U_6 with S^i x=y, allowing earlier visits.
  Put h_i=H_i(z_i), Phi_0=12 and Phi_i for i>=1 equal to the
  state potential P_i in the proof of L14166. Use binary logs.
  For integers a>=0, n>=1 set
  E=5n-2(h_(a+n)-h_a)+Phi_a-Phi_(a+n),
  U=1+log z_a, R=n/U and H=floor(log_8 R).
  (a) If H>=64 then E+1>=H^2/100.
  (b) Along every sequence of a,n,y with R tending to infinity,
  liminf E/((log n)^2-(log U)^2) >= 1/672.
  (c) For each fixed such y,
  liminf_(n to infinity) (5n+12-2h_n)/(log n)^2 >= 1/672.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L14166, L15978]
created: 2026-12-27T08:01:42Z
updated: 2026-12-27T08:08:57Z
---

# theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/_proof|_proof]]: Pair changes of winner so the tight cycle has zero error in
either phase. If too few errors remain, align their positions
and use two auxiliary polynomials to contradict divisibility
at three. Sum the error counts on disjoint intervals.

[[theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/evidence/_index|evidence/]]: Recompute the winning source at every depth through 52 on
113 targets. Check the growth bounds, both phases of pair
cancellation, the telescoping sum, and arithmetic margins.

***

**At each fixed unit target above one, twice the optimal duration
falls below $5n+12$ by at least $(1/672-o(1))(\log_2 n)^2$.**

## Statement

Use binary logarithms unless a base is shown. On the positive
integers $U_6$ coprime to six put
$$
 g(x)=\nu_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 H_i(x)=\sum_{0\le t<i}g(S^t x).
$$
Take $y\in U_6$ above one. For each integer $i\ge0$ let $z_i$
minimize $x2^{-H_i(x)}$ over $x\in U_6$ with $S^ix=y$, allowing
earlier visits. Write $h_i=H_i(z_i)$. In particular $z_0=y$
and $h_0=0$. Use $\Phi_0=12$ and for $i\ge1$ take $\Phi_i=P_i$
from the state table and transition rules of the
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|proof of L14166]].

For integers $a\ge0$, $n\ge1$ set
$$
 E=5n-2(h_{a+n}-h_a)+\Phi_a-\Phi_{a+n},\qquad
 U=1+\log z_a,\qquad R=n/U,\qquad H=\lfloor\log_8 R\rfloor.
$$

**(a)** If $H\ge64$ then $1+E\ge H^2/100$.

**(b)** Along every sequence of $a,n,y$ with $R\to\infty$,
$$
 \liminf\frac{E}{(\log n)^2-(\log U)^2}\ge\frac1{672}.
$$

**(c)** For each fixed such $y$,
$$
 \liminf_{n\to\infty}\frac{5n+12-2h_n}{(\log n)^2}\ge\frac1{672}.
$$

## What it says

The interval compares the winners at two depths to the same
target. They can follow different paths. Its scale uses the
source at the starting depth. The denominator in (b) equals
$\log R\cdot\log(nU)$, so keeping both factors matters for
large sources. At a fixed target (c) gives
$h_n\le 5n/2+6-(1/1344-o(1))(\log n)^2$.

## What it does not give

The estimates permit $h_n/n$ to approach $5/2$. They give no
positive lower bound on the fraction of changes with a loss.
The hypothesis in (a) restricts the length relative to the
size of $z_a$.

## What was on file and what is new

At $a=0$ we have $E=5n+12-2h_n-\Phi_n$.
[[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/_index|L15978]]
gives an elementary logarithmic estimate at all depths and a
bound of order $(\ln R)^{4/3}/(\ln\ln R)^{1/3}$ for large $R$
using a count of admissible scales. Here an elementary argument
gives at least order $(\log R)^2$ for large $R$.

The signed walks in
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543]]
have $2x'=3x+a$ with $|a|\le2$. The
[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_proof|proof of L13721(b)(i)]]
groups nearby positions of their nonzero errors. Here two
changes at a time give $9W'=32W+b$ with signed errors whose
size may grow exponentially in the total loss. The simultaneous
approximation and auxiliary polynomial argument adapts Mo Li,
[A uniform log-squared bound for powers of 3/2](https://hexagonmath.org/pdf/2612.06378),
Sections 2 to 4. The proof gives the arithmetic in full and
imports no result from that paper or the two walk comparisons.

## Standing

Proved, tier 0. The statement and argument come from working
notes on the squared logarithm bound for inverse durations.
Two GPT-6.3 Astra readers independent of the source writer
and card author checked the source argument. The card author
derived the recurrence, the polynomial estimates, and the
uniform summation here. Two further GPT-6.3 Astra readers
independently checked this proof, including the uniformity
in the starting depth. These readings confer no tier.

**Dependency roles.** The proof of L14166 gives uniqueness,
the state potential, and the comparisons for changes of winner.
Section 1 of the
[[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/_proof|proof of L15978]]
gives the interval decomposition into groups of tight pairs
and at most twelve other changes per group. We use these
elementary inputs at tier 0. The Subspace Theorem and scale
count used later in L15978 play no role here.

## How to verify

In the [proof](_proof.md) check the two phases of the repeated
pair, the rounding of the simultaneous approximations, and the
valuation at three of each auxiliary polynomial. In the last
sum allow $J$ to grow arbitrarily fast relative to $H$.
The [[theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/evidence/_index|finite checks]]
cover the recurrence and the numerical margins.

## Roadmap

The paper's fixed-target question remains open in this argument.
To obtain a linear deficit it would suffice to force a positive
fraction of nonzero errors in (3) of the proof whenever
$E=o(n)$ on intervals starting at depth zero for a fixed target.
