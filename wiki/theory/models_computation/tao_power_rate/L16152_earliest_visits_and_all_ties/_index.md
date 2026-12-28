---
name: theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties
desc: |
  In a long window the first actual visit and the logarithm
  of its multiplicity converge jointly after rescaling.
  Conditional on hitting, the unique multiple of the window
  length attains the minimum with high probability.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L16152
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2x)=x, T(2x+1)=3x+2. Fix finite F of positive
  integers whose visiting set has natural density p>0.
  This includes F={1}. Let b>L be positive integers,
  B=b-L -> infinity, L/sqrt(B) -> infinity. Take x uniform
  on integers in [2^b,2^(b+1)) and consider all integers
  in [x,x+2^L). Let m be the earliest first hit of F
  including date zero and M the number of starts hitting
  first at m. Take m=infinity, M=1 if all miss.
  Put theta=log_2 3, gamma=1-theta/2, sigma=theta sqrt(B)
  /(2 gamma^(3/2)), A=(sigma/theta) log_2(L/sqrt(B)).
  Run coalescing standard Brownian motions to time one
  from a countable dense set in [0,infinity) including 0.
  Mark each endpoint independently with probability p,
  independently of the paths. Let V_p be the first marked
  endpoint in increasing order and R_p the supremum of its
  starting positions. Then ((m-L-B/gamma)/sigma,log_2(M)/A)
  converges jointly to (V_p,R_p). Some start hits with
  probability tending to one. The unique multiple of 2^L
  in the window hits with probability tending to p.
  Conditional on this hit it attains m with probability
  tending to one and the joint limit becomes (V_1,R_1).
  The R_p survival probability at r>=0 is the expectation
  of (1-p)^(N(r)-1) for N(r) distinct images from [0,r],
  with 0^0=1. It equals the Fredholm Pfaffian of L16147
  at interval length r and argument 1-p. The probability
  V_p>u is the expectation of (1-p)^D(u), D(u) the number
  of distinct images at or below u. For p<1, R_p and V_p
  have equal upper and equal lower limits of minus the
  natural log of the right tail at u divided by u as
  u tends to infinity. The density of V_1 at u restricted
  to R_1>=r is phi(u) Phi(u-r)+phi(u-r) Phi(-u), using
  standard normal density and distribution. For odd targets
  the ordinary map has the same minimizing set with
  probability tending to one and the same results with
  time center L+3B/(2 gamma), scale (1+1/theta) sigma.
  [map: positive shortcut T and ordinary Collatz]
status: proved
tier: 0
depends_on: [L14130, L16147, L16149]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/_proof|_proof]]: Bound prefix counts at first contraction and supply
prefixes by inverse odd steps. Match their exact
first visits on bounded date intervals and sum a
uniform tail over the later intervals.

[[theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/evidence/_index|evidence/]]: Enumerate finite windows on both clocks. Construct
inverse prefixes at two larger window lengths and
test exact first visits by forward iteration.

***

**The earliest visit and the number of starts tied for
it come from the same marked Brownian endpoint. Its
position gives the time fluctuation. The right edge of
its starting interval gives the logarithmic count.**

## Statement

Assume the rational Subspace Theorem at $\infty,2,3$.
Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Fix a finite set $F$ of positive integers. Let $\tau(y)$
be its first visit time from $y$, allowing time zero
and using $\infty$ on avoidance. Require
$$
 p=\lim_{X\to\infty}X^{-1}\#\{1\le y\le X:\tau(y)<\infty\}>0 .
$$
This includes $F=\{1\}$. For positive integers $b>L$ take
$$
 B=b-L\to\infty,\qquad L/\sqrt B\to\infty .
$$
There is no upper bound on $L/B$. Take $x$ uniformly on
the integers in $[2^b,2^{b+1})$ and use
$$
 \mathcal W=[x,x+2^L)\cap\mathbb Z,\qquad
 y_0=2^L\lceil x/2^L\rceil .
$$
Put $m=\min_{y\in\mathcal W}\tau(y)$, and for $m<\infty$
let $M$ count all $y\in\mathcal W$ with $\tau(y)=m$.
Use $M=1$ when $m=\infty$. Write
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 \sigma_B=\frac{\theta\sqrt B}{2\gamma^{3/2}},\quad
 A_B=\frac{\sigma_B}{\theta}\log_2\frac L{\sqrt B}.
$$

Run standard Brownian motions from a countable dense
subset of $[0,\infty)$ containing zero, independent up
to contact and identical thereafter. Write $U(z)$ for
the position from $z$ at time one. Mark each distinct
position independently with probability $p$, independently
of the motions. Let $V_p$ be the least marked position
and $R_p=\sup\{z:U(z)=V_p\}$.

**Earliest visit.** With probability tending to one some
start in $\mathcal W$ visits $F$. Jointly in distribution,
$$
 \left(\frac{m-L-B/\gamma}{\sigma_B},\,
             \frac{\log_2 M}{A_B}\right)
               \ \Longrightarrow\ (V_p,R_p).                   \tag{1}
$$
Use $+\infty$ for the first coordinate if all miss. Also
$$
 \Pr(\tau(y_0)<\infty)\to p,\qquad
 \Pr(\tau(y_0)=m\mid \tau(y_0)<\infty)\to1.                       \tag{2}
$$
Conditional on $\tau(y_0)<\infty$, the limit in (1)
is $(V_1,R_1)$.

**Ordinary steps.** If every member of $F$ is odd, use
instead the map halving evens and sending odd $y$ to
$3y+1$. The set of all starts attaining the earliest
finite visit is identical for the two maps with
probability tending to one. Equations (1) and (2) hold
for ordinary times and multiplicities with time center
$L+3B/(2\gamma)$ and time scale $(1+1/\theta)\sigma_B$.
Keep $A_B$ unchanged.

**Limit laws.** Let $N(r)$ count distinct images of
starting points in $[0,r]$. Let $D(u)$ count all distinct
images at or below $u$. For $r\ge0$ and real $u$,
with $0^0=1$,
$$
 \Pr(R_p\ge r)=\mathbb E(1-p)^{N(r)-1},\qquad
 \Pr(V_p>u)=\mathbb E(1-p)^{D(u)}.                                \tag{3}
$$
The first expression in (3) equals
$P_r(1-p)=\operatorname{Pf}_{[0,r]}(J-pK)$ with the
kernel and normalization of L16147 (3).
With $\phi,\Phi$ the standard normal density and
distribution function,
$$
 \Pr(V_1\in du,\ R_1\ge r)
     =\big(\phi(u)\Phi(u-r)+\phi(u-r)\Phi(-u)\big)\,du .           \tag{4}
$$
In particular $V_1$ is standard normal and
$\Pr(R_1\ge r)=\operatorname{erfc}(r/2)$.
For $0<p<1$ the two right tails in (3) have the same
upper and the same lower limits of $-u^{-1}\ln\Pr(X>u)$
as $u\to\infty$, for $X=R_p,V_p$.

## What it says

The start $y_0$ is the unique multiple of $2^L$ in the
window. Its conditional success in (2) concerns the exact
integer minimum. The scale in (1) counts every start at
that date even when different prefixes lead to the same
later path.

## What it does not give

The target is fixed. No claim that $p=1$ for the target
one, rate of convergence in (1), or relative estimate
of $M$ follows. Equality of the two minimizing sets at
every finite size is unnecessary.

## Comparison

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index|L15498]]
studies the distance to a visitor. L16149 follows
classes from prescribed dates. Here the minimum ranges
over actual starts in the entire window. To count its
ties one also needs many different prefixes producing
one and the same first visit.

## Standing

Proved at the stated hypothesis, tier 0. The card author
(GPT-6) read the working argument on earliest visitors,
reconstructed the upper count and inverse supply, and
derived the late-date exclusion from a uniform block
bound. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the target density and positivity at one.
[[theory/models_computation/tao_power_rate/L16147_critical_window_marks/_index|L16147 (3)]]
gives the finite-interval Brownian Pfaffian.
[[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_index|L16149]]
gives the joint clocks, exact agreements and interval
incidences in (a) and a uniform tail in (b). Part (a)
uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
over the rationals at $\infty,2,3$ for fixed systems
of independent rational linear forms in each fixed
dimension at least two. The library checked the
statement. Its proof is assumed.

## How to verify

In the [proof](_proof.md) check the number of odd
departures in the affine correction, the order of
rounding and the uniform octave comparison. Check that
a lower witness shares the exact date and count of its
class. The [[theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/evidence/_index|finite checks]]
compare both clocks and construct distinct prefixes.

## Roadmap

The limit uses the natural density as a parameter.
Estimating that density for a given target remains a
separate question.
