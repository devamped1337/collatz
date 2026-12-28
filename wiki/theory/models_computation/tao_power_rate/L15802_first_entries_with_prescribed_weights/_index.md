---
name: theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights
desc: |
  Optimize first-site and clock reports with finitely many
  prescribed input weights. For two weights the continued
  fraction of their ratio governs the sharp site exponents
  and the finiteness of the clock constant.
tags: []
sources: []
id: L15802
statement: |
  Use the positive shortcut T(2x)=x,T(2x+1)=3x+2. For
  a uniform integer in (aX,bX], fixed 0<=a<b, record the
  first site in [1,Y] (1), also the date (2), also the
  number of earlier odd departures (3). Allow time zero
  and keep absence separate. Let integral Y and X/Y tend
  to infinity. Put M_1=Y, M_2=M_3=Y sqrt(log_2(X/Y)).
  Use m labelled inputs with fixed finite types. Assume
  type proportions and relative weights tend to positive
  pi_l,w_l with sum pi_l=sum pi_l w_l=1, normalizing
  actual input weights to sum one. At m/M_i -> s>0 finite,
  the minimum total variation error of deterministic reports
  on these inputs tends to D_{i,w,pi}(s) given by (1).
  It is continuous, strictly between 0 and 1, with limits
  1 at zero and 0 at infinity. In these functions as s grows,
  rational rank r gives a lower bound of order s^(-r).
  If the weight group is gZ, g>0, the error is asymptotic
  to the equal weight limit at s/g, eventually equal for
  the site alone. Otherwise it is little-oh of the equal
  weight limit. For two weights of irrational ratio with
  continued fraction denominators q_k, the lower and upper
  limits of minus the logarithm of the site error over ln s
  are 1+1/Lambda and 2, Lambda=limsup (ln q_{k+1})/(ln q_k).
  Site error has order s^(-2) iff partial quotients are bounded.
  For (2),(3) put theta=log_2 3, c=theta/(2(1-theta/2)^(3/2)),
  h=log_2(b/a)/theta (infinite at a=0). Then
   s D_{i,w,pi}(s)/(ln s)^(alpha_i-1) -> C_i J(w)
  where alpha_2=1/2, C_2=sqrt(2)c min(1,h)/3. For i=3
  use alpha_3=1/2,C_3=sqrt(2)c h/3 at a>0 and
  alpha_3=3/2,C_3=2 sqrt(2)c/(3 theta ln 2) at a=0.
  For S the nonnegative integer sums of the weights, with
  l<=x<=u the nearest elements of S on each side,
   J=max_(0<=t<=1) integral_0^infinity
      min((1-t)(x-l),t(u-x)) dx/x.
  J is positive, finite iff the integral of dist(x,S) dx/x
  above one converges, then uniquely maximized in (1/e,1/2).
  For two weights of irrational ratio finiteness is
  equivalent to sum_k (ln q_{k+1})/q_k < infinity.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15800, L15801]
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/_proof|_proof]]: Pass finite allocations to a constrained integral. Restore
individual supplies after scalar rounding using a mean
gap bound. Group the gaps by consecutive denominators.

[[theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/evidence/_index|evidence/]]: Compare labelled assignments to type counts, test a scalar
lower bound and check exact averaged gaps on rational grids.

***

**Two kinds of input weight can improve first-site accuracy
by a full power of the sample size. For the clocks, the
continued fractions of the ratio decide when the error
has a finite leading constant at the smaller scale.**

## Statement

On the positive integers use $T(2x)=x$ and $T(2x+1)=3x+2$.
Fix $0\le a<b_0$. Let the integer $Y$ and the ratio $X/Y$
tend to infinity. The target is the law for a uniform start
in $(aX,b_0X]$ of one of the three observations in [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]]
on first entry into $[1,Y]$, allowing time zero and
recording absence. Observation 1 records the site.
Observation 2 adds the time. Observation 3 also includes
the number of earlier odd departures. Write
$$
 M_1=Y,\quad M_2=M_3=Y\sqrt{\log_2(X/Y)}.
$$

Give each of $m$ labelled inputs a weight from a fixed
number $d$ of types. The proportions of the types converge
to $\pi_l>0$ with sum one. Their weights converge to
$w_l>0$, normalized by $\sum_l\pi_l w_l=1$. Divide actual
weights by their actual total to obtain probabilities.
Report one outcome per input by a deterministic rule.
Let $m/M_i\to s\in(0,\infty)$.

The least total variation error tends to
$D_{i,w,\pi}(s)$ given by (1) in the [proof](_proof.md).
This continuous function lies strictly between zero and
one, with limits one at zero and zero at infinity.
In the rest of the statement $s$ tends to infinity
**in the limiting functions**. Use $D_i$ for the equal
weight answer of [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]].

1. If the additive group of the weights is $g\mathbb Z$
   with $g>0$, then $D_{i,w,\pi}(s)\sim D_i(s/g)$.
   For observation 1 equality holds for all large $s$.
   Otherwise $D_{i,w,\pi}(s)=o(D_i(s))$. If the weights
   have rational rank $r$, then
   $D_{i,w,\pi}(s)\gg s^{-r}$.
2. For two weights of irrational ratio $w_1/w_2$, let
   $q_k$ be its continued fraction denominators and
   $\Lambda=\limsup_k(\ln q_{k+1})/\ln q_k$. Then
   $D=D_{1,w,\pi}$ satisfies
   $$
    \liminf\frac{-\ln D(s)}{\ln s}=1+1/\Lambda,\qquad
    \limsup\frac{-\ln D(s)}{\ln s}=2
   $$
   with $1/\infty=0$. One has $D(s)\asymp s^{-2}$
   exactly for bounded partial quotients.

For the two observations with clocks there is a sharper
alternative. Set $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$c=\theta/(2\gamma^{3/2})$ and
$h=\log_2(b_0/a)/\theta$ for $a>0$, $h=\infty$ otherwise.
Use the following constants.
$$
\begin{array}{c|c|c}
 i&\alpha_i&C_i\\ \hline
 2&1/2&\sqrt2 c\min(1,h)/3\\
 3,\ a>0&1/2&\sqrt2 c h/3\\
 3,\ a=0&3/2&2\sqrt2 c/(3\theta\ln 2)
\end{array}
$$
Write $S=\{w\cdot n:n\in\mathbb Z_{\ge0}^d\}$. Let
$l(x),u(x)$ be the nearest values of $S$ below and
above $x$, including equality. Set
$$
 \begin{aligned}
 E_t(x)&=\min((1-t)(x-l(x)),\,t(u(x)-x)),\\
 J(w)&=\max_{0\le t\le1}\int_0^\infty E_t(x)\frac{dx}{x}.
 \end{aligned}
$$
Allow infinity in the maximum. For $i=2,3$,
$$
    \frac{sD_{i,w,\pi}(s)}{(\ln s)^{\alpha_i-1}}
               \longrightarrow C_i J(w).
$$
The limit is positive. It is finite exactly when
$\int_1^\infty \operatorname{dist}(x,S)\,dx/x<\infty$.
Then the unique maximizing $t$ lies in $(1/e,1/2)$.
For two weights with irrational ratio the condition
is equivalent to the Brjuno sum
$$
                  \sum_k\frac{\ln q_{k+1}}{q_k}<\infty .
$$
Formula (7) in the proof gives a scalar equivalent for the
error of either clock observation for all finite weight lists.

## What it says

With fixed positive proportions, relative weights $1,2$
give site error of order $s^{-1}$. Weights $1,\sqrt2$
give order $s^{-2}$. In the latter case the error with
time included is of order $1/(s\sqrt{\ln s})$. For
starts through $X$, adding the odd count changes this
last order to $\sqrt{\ln s}/s$.

## What it does not give

The inputs must keep their specified weights. Their
reports can be chosen freely, with repetitions allowed.
No assertion is made about a particular arithmetic
progression realizing the optimum, or about relative
errors if both scales and the ratio $m/M_i$ grow together.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]] optimizes over equal weights and also computes
the separate loss when only the number of distinct
outcomes is bounded. [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]] gives the underlying local
law of both clocks. Here each type has a separate finite
supply. The scalar error from attainable weights alone
determines both clock errors to leading order, even for
weight ratios with very large partial quotients.

The search covered first-site and timing results,
arithmetic progressions and optimal sampling in the
register and the related proofs. The argument below
derives the rounding estimates and the reduction to
continued fractions.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
limit, arithmetic alternatives, two-weight criterion and
threshold independently of the writers and the card author. The
card author derived the argument in full, including the
revisions. No step rests solely on a reading report. The
revisions make explicit the order of the cutoff limits and the
allocation bound for small sample ratios.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|L15800]] supplies the uniform positive
lower bound on nonzero site amplitudes and their absolute
continuity. [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]] supplies the three limiting amplitudes,
phase convergence, and equal weight equivalents. No
further input on first visits is required.

## How to verify

Read the [proof](_proof.md), in particular the two
directions of the finite allocation limit, the
correction of the type budgets and the spacing bounds.
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
