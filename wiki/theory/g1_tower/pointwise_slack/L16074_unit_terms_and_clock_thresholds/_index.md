---
name: theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds
desc: |
  Matching powers of two modulo powers of three builds
  short unit sums at each large height and long ordered
  paths with toll one. The paths force lower bounds on the
  dyadic cutoff in uniform finite-path inequalities.
tags: []
sources: []
id: L16074
statement: |
  Logs are binary, theta=log 3 and 0<eta<1.
  (a) For every sufficiently large integer P one can write
  2^P=3^R m+sum_(i=1..E) 2^a_i 3^b_i with R,m positive
  integers, gcd(m,6)=1, m<2^((1-eta)P), and a_i,b_i
  nonnegative integers. One term is 1. Repetition is
  allowed. Every E from 2+ceil(ceil(eta P/theta)/g) to P
  works, where g is largest with 2*3^(g-1)<=(1-eta)P/2.
  In particular for each 0<c<1/eta and all large E this
  works at P=floor(c E log E).
  (b) For any integers g,k,r>=1 there is an r-edge path of
  positive banks prime to six with m_r=1 and
  2^K_i m_(i+1)=3^D_i m_i+1, D_i>=g and k<=K_i<=k+W-1,
  W=2*3^(g-1). With N=sum K_i it has
  (1-eta)N-log m_0>r(theta g-eta(k+W-1)).
  Thus L8864 requires k_star>=632 if h<=5 and k_star>=466
  if h=6. (c) L8864 with h,k_star,B0 implies L8843 at
  max(h,k_star,50) with B0 and L8833 at max(h,k_star)
  with A_h=1 and B_(M,c)=B0 throughout. L8843 at k0
  with B0 implies L8859 with h=k0, A=0, lambda0=1,
  epsilon=1/50 and the same B0.
  [map: unlinked unit equations and generalized positive reset paths]
status: proved
tier: 0
depends_on: [L8843, L8864]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/_proof|_proof]]: Match the lowest remaining ternary digits with one power
of two. For an ordered path choose the binary clock first,
then divide out the entire ternary part of the difference.

[[theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/evidence/_index|evidence/]]: Reconstruct unit sums at three term counts per height
and recover backward paths by forward iteration. Check
the strict cutoff comparisons using integer powers.

***

**One full period of two modulo a power of three suffices to
choose the preceding bank at every step of a unit-toll path.**

## Statement

Use binary logarithms and put $\theta=\log 3$. Fix $0<\eta<1$.

**(a) Unlinked terms.** For every sufficiently large integer
$P$ let $g$ be largest with $2\cdot3^{g-1}\le(1-\eta)P/2$.
For every integer
$$
 2+\left\lceil\frac{\lceil\eta P/\theta\rceil}{g}\right\rceil
 \le E\le P
$$
there is a representation
$$
 2^P=3^R m+\sum_{i=1}^E 2^{a_i}3^{b_i},
 \qquad m<2^{(1-\eta)P}.                                     \tag{1}
$$
Here $R,m$ are positive integers, $\gcd(m,6)=1$, and the
exponents $a_i,b_i$ are nonnegative integers. At least one
summand is one. Pairs may repeat. In particular, for every
$0<c<1/\eta$ and all sufficiently large $E$ we can take
$P=\lfloor cE\log E\rfloor$.

**(b) Ordered terms.** For any integers $g,k,r\ge1$ put
$W=2\cdot3^{g-1}$. There is a path with positive integer banks
$m_i$ prime to six, $m_r=1$, and integer clocks satisfying
$$
 2^{K_i}m_{i+1}=3^{D_i}m_i+1,\quad
 D_i\ge g,\quad k\le K_i\le k+W-1\qquad(0\le i<r).
$$
With $N=\sum_i K_i$ it has
$$
 (1-\eta)N-\log m_0>r\big(\theta g-\eta(k+W-1)\big).            \tag{2}
$$
Consequently the uniform threshold of L8864 requires
$k_\star\ge632$ if $h\le5$ and $k_\star\ge466$ if $h=6$.

**(c) Conditional comparisons.** L8864 with constants
$h,k_\star,B_0$ implies L8843 with $k_0=\max(h,k_\star,50)$
and the same $B_0$. It also implies L8833 with cutoff
$\max(h,k_\star)$, coefficient one, and $B_{M,c}=B_0$
for all sources and envelope parameters. L8843 at $k_0$
with $B_0$ implies L8859 with $h=k_0$, $A=0$,
$\lambda_0=1$, $\epsilon=1/50$, and the same $B_0$.

## What it says

In (1) the signed relation is primitive and has no vanishing
proper nonempty subsum. Its largest absolute coordinate is
$2^P$ and the product of all parts prime to six is $m$.
Thus its log height can reach $(1/\eta-o(1))E\log E$ at
an exact term count. A finiteness test on such relations
by term count alone must eventually cut below the lower
endpoint in (a), which is $(\eta+o(1))P/\log P$.

In (2) the terms really are ordered. The binary exponents
increase strictly and the ternary exponents decrease strictly
after composing the edges. Any path bound with right side
$Ar+B$ for the left side of (2) must have
$A\ge\theta g-\eta(k+W-1)$ if it covers these paths and $B$
is independent of length and source.

## What it does not give

The free clocks need not be the clocks of successive odd
runs on one orbit. In particular (2) gives no such restriction
on the slope in
[[theory/g1_tower/L15003_linear_loss_implies_linear_floor/_index|L15003, where the paths come from actual anchors]].
No cycle is asserted at the two large cutoffs, and the
existential statement of L8864 is not refuted. The implications in (c)
prove none of their antecedents.

## What was on file and what is new

The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/unit_term_reach|term-count analysis, Proposition D and Corollary T]]
uses a greedy real approximation with both banks one.
Part (a) allows the initial bank to vary and improves the
coefficient for the unlinked class.
The
[[research/spine_potential/pointwise_slack/thresholds|finite cycle controls]]
and
[[theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/_index|L15212(e)]]
bound the clock cutoffs by repetition. Part (b) reaches
larger dyadic cutoffs for small $h$ by varying the source.
[[theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_index|L8865]]
relates L8864 to L8859 directly with zero linear allowance.
Part (c) compares the intervening finite-path estimates.
These are internal comparisons.

## Standing

Author-recorded at tier 0. Research writers supplied the
modular construction, the ordered-path question, and the
conditional comparisons in working notes. The GPT-6 card
author read the arguments, derived the exact-count version,
constructed the shorter backward recursion, derived the
comparisons, and wrote the [checks](evidence/_index.md).
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/g1_tower/pointwise_slack/L8864_uniform_clock_threshold/_index|L8864]]
supplies the proposed inequality tested in (b) and assumed
in the first two implications of (c).
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|L8843]]
is the hypothesis for the last implication of (c). Neither
is assumed in either construction.

## How to verify

In the [proof](_proof.md) check the reserve of powers of
two for splitting, the coprimality of each backward quotient,
and the strict sign at the two extreme cutoffs. Replay the
[finite examples](evidence/_index.md).

## Roadmap

The constructions and comparisons are complete. Upper bounds
that use the additional constraints of an actual orbit require
a separate argument.
