---
name: theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth
desc: |
  Requiring payment at each odd inverse step gives separate
  sharp scales for the rate and the available credit. A
  uniform credit cap controls even a freely chosen initial
  credit. The limiting visitor density is left undetermined.
tags: []
sources: []
id: L16131
statement: |
  On the odd first-visit tree of one for Ux=odd part of
  3x+1, remove the loop and write Kf(y)=sum_(Ux=y,x>1)
  (y/x)f(x), I(y)=1_(3 does not divide y). Fix 0<=a<=1,
  c=(1-a)I+a K1, alpha=(2+a)/3, b=lim_j K^j1(1),
  A=alpha b. For each horizon n use nonnegative finite
  h,g on levels 0 through n with Kh>=h, h+Kg<=c+g and
  finite sums on levels below n. Put t=h(1). Constants
  c_*,C>0 below are absolute.
  (i) Require g(1)=o(n). Cap h at levels i=1,...,n by
  u_(n,i)>0 nondecreasing in i with u_(n,1) tending to
  infinity. If sum_(i=1)^n 1/u_(n,i) tends to D in
  [0,infinity], every sequence has limsup t<=A-c_* min(D,1)
  and some have liminf t>=A-C min(D,1). For D=infinity,
  t tends to zero for every sequence. The lower bound is
  realized by starting at depth n with h=alpha,g=0, using
  h=min(cap,Kh), g=(h+Kg-c)_+ upwards with no root cap,
  dropping gaps above 10n throughout and extending by zero.
  (ii) For fixed B,D in [1,infinity] require h<=Bn,
  g<=D n ln n everywhere, also g(1)=o(n) if D=infinity.
  For W=min(B,D), every sequence has limsup t<=A-c_*/W
  and there exist pairs with liminf t>=A-C/W and
  g(1)=O(sqrt(ln n)).
  (iii) With only g<=G everywhere, G>=0, write T_n(G)
  for the supremum of t. Uniformly for large n,
  T_n(G)<=A-c_* min(1,n ln n/(1+G))+C(1+G)/n^2.
  For fixed d>0, c_*d<=liminf (T_n(d n^2)-A)
  <=limsup (T_n(d n^2)-A)<=Cd. For G=n ceil(sqrt n),
  T_n(G) tends to A. The proof's finite recursion with gaps
  through R>=6 computes T_n(G) to absolute error at most
  (G+7) 2^(-R) sum_(j=1)^n 6^j. [map: positive odd return U]
status: proved
tier: 0
depends_on: [L13779, L16020, L16023, L16106]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/_proof|_proof]]: Compare the paid flow to a conserved reference measure
on whole levels. Use excursions at separated depths for
a lower bound on losses. Prune the reference measure for
the reverse bound. Pool the slopes and feasible endpoints
to compute the exact finite optimum.

[[theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/evidence/_index|evidence/]]: Compare the recursive feasible endpoints and all cost
slopes with a direct allocation in order of marginal
price. Check cuts and balances for moving rate caps.

***

**A linear bound on the rate leaves a fixed loss at each
large horizon. The corresponding bound on credit has an
extra logarithm, even with free choice of initial credit.**

## Statement

For positive odd integers put $Ux=\operatorname{oddpart}(3x+1)$.
Use the first-visit tree of one with the loop deleted. Write
$D_i$ for depth $i$, counting odd steps, and put
$$
 Kf(y)=\sum_{Ux=y,\ x>1}(y/x)f(x),\qquad I(y)=\mathbf1_{3\nmid y}.
$$
Call $y$ a unit when $I(y)=1$. Fix $0\le a\le1$ and define
$$
 c=(1-a)I+a K1,\qquad \alpha=(2+a)/3,\qquad
 b=\lim_j K^j1(1),\qquad A=\alpha b.
$$
At horizon $n$ choose pointwise finite $h,g\ge0$ through
depth $n$, requiring finite sums and
$$
             Kh\ge h,\qquad h+Kg\le c+g                          \tag{1}
$$
at every site of depth less than $n$. The root rate is
$t=h(1)$ and the initial credit is $g(1)$. The functions
can change with $n$. The constants $c_*,C>0$ below are
absolute, with $1/\infty=0$.

**Moving bounds.** Suppose $g(1)=o(n)$. At depth $i=1,\ldots,n$
require $h\le u_{n,i}$, where every row is positive and
nondecreasing and $u_{n,1}\to\infty$. If
$D_n'=\sum_{i=1}^n u_{n,i}^{-1}\to D$ in $[0,\infty]$, then
$$
 \limsup t\le A-c_*\min(D,1),\qquad
 \liminf t\ge A-C\min(D,1) \ \text{is achievable}.               \tag{2}
$$
If $D=\infty$ then $t\to0$ for every sequence. For the lower
bound, for all sufficiently large $n$ start with
$h=\alpha,\ g=0$ on the final level. Proceed upwards by
$$
         h=\min(u_{n,i},Kh),\qquad g=(h+Kg-c)_+,                 \tag{3}
$$
omitting the root cap. Keep only gaps $r\le10n$ in
$3x+1=2^r y$ throughout, including in the reward. Extend by
zero off this finite tree.

**Two uniform bounds.** For fixed $B,D\in[1,\infty]$ require
$h\le Bn$ and $g\le Dn\ln n$ everywhere. If $D=\infty$
also require $g(1)=o(n)$. Put $W=\min(B,D)$. Then
$$
 \limsup t\le A-c_*/W,\qquad
 \liminf t\ge A-C/W\ \text{is achievable with }g(1)=O(\sqrt{\ln n}).
                                                                    \tag{4}
$$

**Free initial choice under one cap.** Impose just $g\le G$
everywhere including the root, $G\ge0$. Write $T_n(G)$ for
the supremal rate. For all sufficiently large $n$, uniformly,
$$
 T_n(G)\le A-c_*\min\left(1,\frac{n\ln n}{1+G}\right)
                       +C\frac{1+G}{n^2}.                          \tag{5}
$$
For each fixed $d>0$,
$$
 c_*d\le\liminf_n(T_n(dn^2)-A)
       \le\limsup_n(T_n(dn^2)-A)\le Cd .
$$
With $G=n\lceil\sqrt n\rceil$ the supremum tends to $A$.
The [recursion in the proof](_proof.md) with gaps through
$R\ge6$ computes $T_n(G)$ to absolute error at most
$(G+7)2^{-R}\sum_{j=1}^n6^j$.

## What it says

Under sublinear initial credit, convergence to $A$ in (2)
is possible exactly when $D_n'\to0$, by taking subsequences.
In (5), achieving $A$ itself requires
$G\gg n^{3/2}\sqrt{\ln n}$. A fixed positive excess over $A$
requires and admits credit of order $n^2$. The finite
recursion is rational for rational $G,a$.

## What it does not give

The necessary bound to attain $A$ at finite depth has no
matching sufficiency assertion here. The lower estimate
for $T_n(n\lceil\sqrt n\rceil)$ has no specified convergence
rate. These tests leave $b$ undetermined.

## What was on file and what is new

L16023 gives the unconstrained limiting rate. L16024 gives
initial cost with no ceiling on later credit. L16106 uses
reciprocal capacities without the second inequality in (1).
L16107 tests growth for a single pair through infinite depth.
Here each horizon has a fresh pair satisfying both inequalities.
Bounding the excess on an entire level gives (5) without assuming
a small starting balance. The comparison is with the corpus.

## Standing

Recorded at tier 0. The GPT-6 card author read the working
proofs for finite horizons, moving caps, and initial cost.
The author derived the argument here, using high sites
on a moving level to estimate both the peaks and the excess.
The listed results and proof passages are inputs. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
gives the uniform strict rows at tilt $1/16$ and the
head weights for the ordinary map.
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023]]
supplies the conserved reference measure and comparison
with moving reciprocal rows.
[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_index|L16106, proof Sections 4 and 5]]
gives the trit class estimates, the comparison with a
ternary density on high sites, and the aggregate capacity
bound on a high level.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]]
gives the uniform tail and first norm convergence of the
ternary densities. All inputs are tier 0.

## How to verify

Check the [proof](_proof.md) at the stopping lines in the
upper bounds, the pruning of entire subtrees in the lower
bounds, and the feasible endpoint of each credit function.
The [[theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/evidence/_index|finite checks]]
compare the credit recursion with direct allocations.

## Roadmap

The two growth scales are determined. Evaluating the limiting
rate still requires the mass of the basin of one.
