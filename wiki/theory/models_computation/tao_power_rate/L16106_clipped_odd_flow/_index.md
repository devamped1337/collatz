---
name: theory/models_computation/tao_power_rate/L16106_clipped_odd_flow
desc: |
  Reciprocal capacities on the odd first-visit tree give an
  exact leading constant times the visitor mass. Every minimum
  cut has two limiting depth laws. The visitor mass remains
  undetermined.
tags: []
sources: []
id: L16106
statement: |
  Take T(2x)=x, T(2x+1)=3x+2, Ux the odd part of 3x+1 for
  positive odd x. On the odd first-visit tree of 1 without its
  loop let D_j be depth j, d(y) the natural density of positive
  starts visiting y, kappa=ln(4/3)/2, F(y)=kappa d(y), M=F(1).
  F gives cylinder masses of a finite ray law nu of mass M>0.
  Use Haar probability m on Z_3. For independent gaps of mass
  2^(-g) at g>=1, let R be the density of the stationary law of
  z -> (3z+1)/2^g. Put L its forward density operator,
  A f=min(1,Lf), K_0=lim u^2 m(R>u), theta=E max(0,1-sup_(j>=1)
  product_(i=1..j) 3*2^(-g_i)), c=K_0 theta in (0,infinity).
  For l/n -> t>0 finite, b>0 finite, n A^l(bR/n) -> V_t(b) R
  and n A^l 1 -> V_t(infinity) R in L^1(m), with
  V_t(b)=b/(1+cbt), V_t(infinity)=1/(ct). The maximum flow to
  D_l with capacity n/y at each vertex including the root
  and terminals, and additional terminal cap b F(y) when b
  is finite, tends to M V_t(b) also for b=infinity.
  Write C_n for maximum flow to D_n with capacities 1/y alone.
  Then n C_n -> M/c. For any minimum cut to D_n with crossing
  depth tau and every s in [0,1], the fraction of cut capacity
  at depth >=sn tends to 1-s, and nu(tau>=sn)/M tends to
  (1-s)^2. If j/n -> t in [0,1], the supremum over events
  of the absolute difference between the normalized depth-j
  distributions of any flow carrying (1-o(1)) C_n and of nu
  has lower limit >=max_(0<=s<=t) s(1-s) and upper limit <=t.
  [map: shortcut T and odd return U]
status: proved
tier: 0
depends_on: [L13779, L13897, L14028, L14169, L16023]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16106_clipped_odd_flow

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof|_proof]]: Control repeated clipping by maxima on short intervals of a
stationary chain. Transfer the limit to high integer levels,
then compare optimal cuts with a family of terminal values.

[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/evidence/_index|evidence/]]: Check expected product maxima, compare clipping with
pathwise loss on finite trits, and enumerate separating
cuts with terminal prices on small odd trees.

***

**Every cheapest separating cut has a uniform limiting depth
under its own capacity. Under the visitor law the same cut
is crossed earlier.**

## Statement

Take the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ on positive
integers. For positive odd $x$ let $Ux$ be the odd part of
$3x+1$. Use the tree of odd sites reaching one with edge from
$y$ to child $x>1$ when $Ux=y$. Write $D_j$ for depth $j$.
For $d(y)$ the natural density among all positive starts visiting
$y$, let
$$
 \kappa=\tfrac12\ln(4/3),\qquad F(y)=\kappa d(y),\qquad M=F(1).
$$
The cylinder masses $F(y)$ give a finite measure $\nu$ on
infinite rays of mass $M>0$.

For independent $g_i$ with probabilities $2^{-g}$ at positive
integers $g$, use the forward maps $z\mapsto(3z+1)/2^g$ on
$\mathbb Z_3$. Write $L$ for their averaged action on densities
with respect to Haar probability $m$, $R$ for the stationary
density, and $Af=\min(1,Lf)$. Put
$$
 K_0=\lim_{u\to\infty}u^2m(R>u),\quad
 \theta=\mathbb E\left(1-\sup_{j\ge1}\prod_{i=1}^j
                     3\cdot2^{-g_i}\right)_+,\qquad
 c=K_0\theta\in(0,\infty).
$$
If $l/n\to t\in(0,\infty)$, define
$V_t(b)=b/(1+cbt)$ for $0<b<\infty$ and $V_t(\infty)=1/(ct)$.
Then in $L^1(m)$,
$$
 nA^l(bR/n)\longrightarrow V_t(b)R\quad(0<b<\infty),\qquad
 nA^l1\longrightarrow V_t(\infty)R .
$$

A flow to $D_l$ has nonnegative masses summing over children
to the parent at depths below $l$. Charge the root and terminal
vertices too. With capacities $n/y$ and an additional terminal
cap $bF(y)$ for $b<\infty$, the maximum root mass tends to
$M V_t(b)$ for each $0<b\le\infty$.

Let $C_n$ be the maximum to $D_n$ with capacities $1/y$ alone.
Then $n C_n\to M/c$. A cut meets every path from one to $D_n$,
and costs the sum of its capacities. For any choice of minimum
cut $\mathcal C_n$, with $\tau$ its crossing depth,
$$
 \frac1{C_n}\sum_{y\in\mathcal C_n,\ {\rm depth}(y)\ge sn}
           \frac1y\longrightarrow 1-s,\qquad
       \nu(\tau\ge sn)/M\longrightarrow(1-s)^2
                  \qquad(0\le s\le1).
$$
At $j/n\to t\in[0,1]$ with $0\le j\le n$, let $\Delta_{n,j}$
be the total variation distance (supremum over events) between
the normalized marginals at depth $j$ of a flow to $D_n$
carrying $(1-o(1))C_n$ and of $\nu$. Then
$$
 \max_{0\le s\le t}s(1-s)\le\liminf\Delta_{n,j}
        \le\limsup\Delta_{n,j}\le t .
$$

## What it says

The first factor $K_0$ comes from large stationary densities.
Only a fraction measured by $\theta$ contributes to the leading
loss when several high values occur in succession. On integers,
a near-optimal flow agrees with the visitor distribution at
every depth $o(n)$. They separate by positive total variation
at any fixed positive fraction of the horizon.

## What it does not give

The proof does not determine $d(1)$ or an exact limit of the
total variation at proportional depths. A Haar limit alone
would not give a value at the single integer one.

## What was on file and what is new

L13779 gives the stationary tail and L14169 the uncapped
reciprocal level limit. L16023 constructs the ray measure
and optimizes a budget charged at every step. Here clipping
at each site gives a nonlinear recursion. Its limiting
response to a terminal cap determines both cut laws.
This comparison is with the recorded results only.

## Standing

Proved at tier 0. The GPT-6 card author read the working
argument on clipped inverse trees and derived the proof here,
using moving levels for the integer comparison. The working
argument supplies the stationary calculation and the use of
a terminal reward. The card author read the stated input
results and the cited proof passages, taking them as premises.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]] gives the Haar tail and the
finite-density maximal bound.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1) and proof (5)]] supplies individual
class removal and the last-trit estimate.
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]] gives a higher moment of the product
of the two shortcut parent weights.
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]] identifies the level limit with visitor
density, and [[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023 and proof Section 1]]
supplies the conserved measure, its lower bound on units,
the moving-depth comparison, and the eventual height bound.
All five are tier 0.

## How to verify

In the [proof](_proof.md) check the conditioning error before
taking a maximum, the count of pairs across block boundaries,
the low-input contribution on integer levels, and the equality
point of the affine majorant. The
[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/evidence/_index|finite checks]] test the product
maximum, clipping, and minimum cuts with a terminal reward.

## Roadmap

The leading constant and the two depth laws are determined
in terms of the indicated inputs. Evaluating the root mass
still requires information about the whole basin.
