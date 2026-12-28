---
name: theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings
desc: |
  Under bounds on successive denominators, finitely many
  escaping starts approximate the binary loss at individual
  dates. The two directions of approximation have different
  sufficient exponents. Ordered intervals alone admit
  counterexamples beyond either exponent.
tags: []
sources: []
id: L15864
statement: |
  Use the positive shortcut T, binary logs, theta=log 3,
  Q(x), W_n(x;s), L_n(s) of L15861 and lambda, F_n(X;s)
  of L15862. Let 1/2<rho<1 bound occupation, so distinct
  orbit segments have O(B^rho) sites through B, B>=1.
  Assume either bounded partial quotients of theta, or
  finitely many positive cycles and the following bounds
  on consecutive convergent denominators q,q' at a/q.
  For a/q above theta require q'=O(q^beta_+) for some
  beta_+<1/rho, below theta q'=O(q^beta_-) for some
  beta_-<2/rho-1. Then L_n(s) tends to lambda at every
  fixed s, and lim_(X to infinity) limsup_(n to infinity)
  sup_s abs(L_n(s)-lambda-F_n(X;s))=0. Assume further
  that starts with equal finite completed log phases
  meet, possibly at different dates. For each finite
  height r=Q(x) let m(r) count its starts and x_r be
  any one of them. Then sup_s abs(L_n(s)-lambda) equals
  sup_r (m(r)/r)[T^n x_r odd]+o(1), and its limsup
  equals sup_r m(r)/r, empty suprema zero.
  Separately fix any 1/2<rho<1 and either side with
  threshold d=1/rho above, 2/rho-1 below. For each
  sufficiently small epsilon>0 there is an irrational
  v with q' comparable to q^(d+epsilon) at infinitely
  many convergents on that side and all other next
  partial quotients one. There are real heights
  1<=Y_t<2 increasing weakly to 2 with increments
  u_t=log(Y_(t+1)/Y_t)<=log(4/3), sum u_t^rho finite.
  Let w_t(s) sum 1/b over b=2^(k+s), k integral,
  Y_t<=b<Y_(t+1), P f(s)=(f(s)+f(s+v))/2,
  G_n=sum_(0<=t<=n) P^(n-t) w_t, m=sum_t integral_0^1 w_t.
  At every fixed s the lower and upper limits of G_n(s)
  are m and infinity. The means over 0<=n<M of
  sup_s abs(G_n(s)-m) have lower and upper limits zero
  and infinity. The supremum over s of the means of
  abs(G_n(s)-m) tends to zero. For any irrational v
  with q'>=q^(d+epsilon) infinitely often on the chosen
  side for some epsilon>0, such heights exist with the
  fixed phase limits required only at s=0 and the upper
  limits only required to exceed m and zero respectively.
  [map: shortcut T in the first part only]
status: proved
tier: 0
depends_on: [L13897, L14150, L15861, L15862]
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/_proof|_proof]]: Count short ordered intervals by spacing and by
monotonicity at a fixed lift. Isolate recent dates
using the input residue. Construct large contributions
from either side by choosing consecutive intervals.

[[theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/evidence/_index|evidence/]]: Enumerate one ternary period of inverse rows. Test
the ordering, adjacency, and translated hits in
finite stages on both sides of a rotation.

***

**For ordered crossings the side of a rational approximation
matters. A lower convergent permits a larger gap to the
next denominator than an upper one does.**

## Statement

Use binary logarithms. On the positive integers set
$T(2y)=y$, $T(2y+1)=3y+2$, and $\theta=\log 3$.
Use the crossings of
[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_index|L15861]].
Thus $J_n(x)$ counts odd departures before date $n$,
$Z_n(x)=2^n3^{-J_n(x)}T^nx$ increases weakly to $Q(x)$,
and at $s\bmod1$
$$
 W_n(x;s)=\sum_{k\in\mathbb Z}2^{-k-s}
                [Z_n(x)\le2^{k+s}<Z_{n+1}(x)],\qquad
 L_n(s)=\sum_{x\ge1}W_n(x;s).
$$
Use the normalization of
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862]].
With $\mathcal E=\{x:T^nx\to\infty\}$ set
$$
 \kappa=\lim_{Y\to\infty}Y^{-1}\#\{x:Q(x)\le Y\},\qquad
 \lambda=(1-\theta/2)(1-\kappa),\qquad
 F_n(X;s)=\sum_{x\le X,\ x\in\mathcal E} W_n(x;s).
$$

### Integer crossings

Take $1/2<\rho<1$ such that every segment of distinct
orbit sites has $O(B^\rho)$ sites at most $B$ for $B\ge1$.
The binary entropy $\rho=H_2(\log_3 2)$ works by L14150.
For a convergent $a/q$ of $\theta$ write $q'$ for the
next denominator. Consider the two bounds
$$
 \begin{array}{lll}
 q'\ll q^{\beta_+}, &1\le\beta_+<1/\rho
                          &\text{if } a/q>\theta,\\
 q'\ll q^{\beta_-}, &1\le\beta_-<2/\rho-1
                          &\text{if } a/q<\theta .
 \end{array}                                                  \tag{1}
$$
Assume either that the partial quotients of $\theta$ are
bounded, or that there are finitely many positive cycles
and (1) holds for some fixed exponents. Then
$$
 \begin{aligned}
 L_n(s)&\longrightarrow\lambda\quad\text{for every fixed }s,\\
 \lim_{X\to\infty}\limsup_{n\to\infty}
        \|L_n-\lambda-F_n(X;\cdot)\|_\infty&=0 .
 \end{aligned}                                                \tag{2}
$$
All suprema include endpoints.

For a further conclusion suppose that whenever $Q(x),Q(y)$
are finite and $\log Q(x)\equiv\log Q(y)\pmod1$, the orbits
meet, possibly at different dates. For each attained finite
height $r$ let $m(r)=\#\{x:Q(x)=r\}$ and choose any such
$x_r$. Then, with empty suprema zero,
$$
 \begin{aligned}
 \|L_n-\lambda\|_\infty
       &=\sup_r\frac{m(r)}r[T^nx_r\ {\rm odd}]+o(1),\\
 \limsup_n\|L_n-\lambda\|_\infty&=\sup_r m(r)/r .
 \end{aligned}                                                \tag{3}
$$

### Abstract ordered crossings

Fix any $1/2<\rho<1$. Choose either the upper side with
$d=1/\rho$ or the lower side with $d=2/\rho-1$.
For every sufficiently small $\epsilon>0$ there is an
irrational $v$ with $q'\asymp q^{d+\epsilon}$ at infinitely
many selected convergents on that side of $v$ and all other
next partial quotients one. There are real heights
$1\le Y_t<2$ increasing weakly to two with
$$
 u_t=\log(Y_{t+1}/Y_t)\le\log(4/3),\qquad
 \sum_{t\ge0}u_t^\rho<\infty .
$$
Define
$$
 \begin{aligned}
 w_t(s)&=\sum_{k\in\mathbb Z}2^{-k-s}
                         [Y_t\le2^{k+s}<Y_{t+1}],\\
 \mathcal P_v f(s)&=\tfrac12(f(s)+f(s+v)),\\
 G_n&=\sum_{t=0}^n\mathcal P_v^{n-t}w_t,\qquad
 m=\sum_{t\ge0}\int_0^1w_t(s)\,ds .
 \end{aligned}
$$
For this single sequence of intervals, simultaneously
at every fixed $s$,
$$
 \liminf_n G_n(s)=m,\qquad \limsup_n G_n(s)=\infty .            \tag{4}
$$
Writing $U_M=M^{-1}\sum_{n<M}\|G_n-m\|_\infty$, we have
$$
 \begin{aligned}
 \liminf_M U_M&=0,\qquad\limsup_M U_M=\infty,\\
 \lim_{M\to\infty}\sup_s M^{-1}
                    \sum_{n<M}|G_n(s)-m|&=0.
 \end{aligned}                                                \tag{5}
$$

There is also a version for **any** irrational $v$ with
$q'\ge q^{d+\epsilon}$ infinitely often on the chosen side
for some $\epsilon>0$. In this version the heights can
be chosen so (4) holds at zero with $\limsup_n G_n(0)>m$,
and (5) holds with $\limsup_M U_M>0$ in place of infinity.

## What it says

For any prescribed error in (2), a sufficiently large
fixed cutoff achieves it at every sufficiently late date.
No bound on the periods is needed with bounded partial
quotients. In (4) the one family of intervals
satisfies the small-length and large-length bounds used
on distinct sites. The two orders of taking means and
suprema in (5) still differ.

## What it does not give

Neither alternative for $\theta$ is established here.
The counterexamples choose their rotations and heights.
They give no integer orbits. The estimates leave both
boundary exponents open, and (3) does not evaluate any
time average of the odd departure indicators.

## What was on file and what is new

L15862 controls moving phases after time averaging at
selected scales. The extra hypotheses here permit one
to remove that averaging. The two examples test the use
of interval order and occupation alone for this step.

**Search scope.** On 2026-12-27 the ledger, related
theory, research, and library cards and proposed threshold
results were checked for binary crossings, moving phases,
and binomial rotations. No external priority search was
made.

## Standing

Proved, tier 0. The argument comes from working notes on
ordered crossings. The card author (GPT-6) derived the
directed bounds, the passage to actual starts, the
separation formula, and both examples. The inputs below
are taken at their stated scope. No verification record
is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_index|L15861]]
gives the absolute bound on early dates and identifies
finite heights with escape.
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862]]
supplies the normalization, phase integral, recursion,
and lower bound off finite sets.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
controls the initial residue at moduli three and $3^A$
for fixed $A$.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
supplies the elementary occupation exponent. One may
also take any $\rho$ above its $s_0$ and below one using
the finite-place
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem (1.1)]]
over $\mathbb Q$ at $\infty,2,3$ through that claim.
The library checked the statement. This additional input
is unnecessary for the entropy exponent.

## How to verify

In the [proof](_proof.md) check the direction of motion
at fixed lift, the treatment of repeated laps, and the
order of the cutoffs. For the examples check that the
selected indices remain central throughout the stated
time intervals. The
[[theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/evidence/_index|finite tests]]
use exact inverse rows and rational rotations.

## Roadmap

The directed bounds are sufficient under the cycle
condition. Convergence at phase zero for $\log_2 3$
without these additional hypotheses remains open.
