---
name: theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets
desc: |
  The optimal unit path of depth n falls short of the duration
  bound by more than any constant times log n at a fixed target.
  For moving targets the scale is n divided by the bit length
  of the target. The estimates leave a linear deficit undecided.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
id: L15978
statement: |
  Let U be the positive integers coprime to six. For x in U set
  g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x) and H_i(x)=sum_(0<=t<i) g(S^t x).
  For each y in U above one and integer i>=0 let z_i minimize
  x 2^(-H_i(x)) over x in U with S^i x=y, allowing earlier visits.
  Set h_i=H_i(z_i). For n>=0 integral write s_n=5n+12-2h_n,
  Y=log_2 y, R=n/(1+Y), theta=log_2 3, b=5/2-theta,
  r=(5/2)/theta and B=(41+Y)/b.
  (a) s_n>=log_r(1+n/B)-1.
  (b) With the rational Subspace Theorem at infinity, 2, and 3,
  s_n/log_2 R tends to infinity along every sequence with R
  tending to infinity. For each fixed y, s_n/log_2 n tends to infinity.
  (c) With L15388(A) there are absolute c>0 and R_0>e such that
  for all such n,y with R>=R_0,
  s_n>=c (ln R)^(4/3)/(ln ln R)^(1/3).
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L14166, L15388]
created: 2026-12-27T07:37:41Z
updated: 2026-12-27T08:07:17Z
---

# theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/_proof|_proof]]: Tight pairs cancel after an affine change of variable.
A small loss on a long interval gives few remaining terms.
Grouping nearby terms separates the valuations at two
while keeping a large gain at three.

[[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/evidence/_index|evidence/]]: Compute optimal unit sources by forward tests at each possible
duration. Check the shifted prefix identity, a decrease in
duration, and repeated pairs in the equality classes.

***

**At a fixed unit target above one the deficit in twice the
optimal duration grows faster than the logarithm of the depth.**

## Statement

Let $U$ consist of the positive integers coprime to six. Write
$$
 g(x)=\nu_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 H_i(x)=\sum_{0\le t<i}g(S^t x).
$$
For $y\in U$ above one and each integer $i\ge0$, take the unique
minimizer $z_i$ of $x2^{-H_i(x)}$ among $x\in U$ with $S^i x=y$.
Earlier visits to $y$ are allowed. Set $h_i=H_i(z_i)$, so
$z_0=y$ and $h_0=0$. For an integer $n\ge0$ put
$$
 s_n=5n+12-2h_n,\quad Y=\log_2 y,\quad R=\frac n{1+Y},
 \quad \theta=\log_2 3,\quad b=\frac52-\theta,\quad
 r=\frac{5}{2\theta},\quad B=\frac{41+Y}{b}.
$$

**(a)** For all these targets and depths,
$$
 s_n\ge\log_r(1+n/B)-1.
$$

**(b)** With the rational Subspace Theorem at infinity, two,
and three, $s_n/\log_2 R\to\infty$ along every sequence with
$R\to\infty$. In particular $s_n/\log_2 n\to\infty$ at fixed $y$.

**(c)** With L15388(A), there are absolute constants $c>0$ and
$R_0>e$ such that for every such $n,y$ with $R\ge R_0$,
$$
 s_n\ge c\frac{(\ln R)^{4/3}}{(\ln\ln R)^{1/3}}.
$$

## What it says

The winner maximizes $2^{H_i(x)}y/(3^i x)$. At depth two to
$11$, the path from $37$ through $7$ beats the one from $19$
through $29$ since $37/32<19/16$. Each source uses its own
duration. The elementary estimate (a) gives coefficient
$1/\log_2 r$ on $\log_2 n$ for fixed $y$. Part (b) allows
any fixed coefficient eventually. Part (c) quantifies the gain
even when the target grows with $n$, provided $R$ grows.
The elementary argument in
[[theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/_index|L15979]]
uses the decomposition in Section 1 of the proof below to give
a squared logarithm bound, including for intervals of depths.

## What it does not give

Even (c) allows a sublinear deficit. None of the estimates
bounds the limiting upper slope strictly below $5/2$ at any
specified target. Equality in the universal duration bound at
arbitrarily large depths with moving targets is compatible with
(a), since $s_n=0$ forces $n\le(41+Y)/\theta$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
gives the envelope and its equality classes. The paper's
corollary on rigidity in the inverse duration section bounds
$s_n$ below by $\log_{32}(1+R)-1$. Part (a) uses the growth
of the source along each repeated block more precisely.
Parts (b) and (c) count intervals with small total loss.
This comparison concerns those two arguments only.

## Standing

Proved, tier 0. The statements and arguments come from working
notes on duration at fixed targets and on the quantitative
deficit. Separate GPT-6.3 Astra readers independent of the
source writers and the card author checked the source arguments.
The card author derived the estimates here, using the same
integer vectors for both (b) and (c). The cited inputs are used
at their recorded standing. Two further GPT-6.3 Astra
readers, independent of the card author and each other,
checked the proof of all three parts here, including the
uniform bound on the number of scales. The readings
confer no tier.

**Dependency roles.** The
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|proof of L14166]]
supplies attainment, the potential, and the direct transitions
in all three parts. For (b) the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
confines integer vectors to finitely many proper subspaces
at fixed dimension, using coordinate forms with one sum at
three. The library checks the page-image statement and imports
the theorem. For (c) we use the geometric grid count of
[[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_index|L15388(A)]]
at $\eta=1/100$ with growing dimension. Both claims are tier 0.

## How to verify

In the [proof](_proof.md) check the potential at depth zero,
the cancellation through each full pair, and the separation
at two after grouping adjacent positions. Compare the fixed
dimension in (b) with the count of admissible scales in (c).
The [[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/evidence/_index|finite checks]]
test changes of winner and the exact identities.

## Roadmap

The paper's question on duration at a fixed target remains
open in this argument. It asks whether each fixed $y>1$ in $U$
has $\limsup_{n\to\infty}h_n/n<5/2$. This would require
$s_n\ge c_y n$ for some $c_y>0$ at all sufficiently large depths.
