---
name: theory/g0_cycles/L15896_shapes_with_a_small_side
desc: |
  Restrict one opposite-sign side of a shape to an
  initial segment of length L. A mean over nonzero
  shifts gives a bound linear in L at every power
  scale, with finer estimates on two ranges.
tags: []
sources: []
id: L15896
statement: |
  Assume Bourgain's Theorem 4 (3.19) uniformly for
  the smooth normalized families specified in L15881,
  and Robert and Sargos Theorem 1 (1.9). Let integers
  K tend to infinity, lambda=2^(1/K), C>0, 0<=alpha<=1,
  0<=delta<1 fixed, L=K^(alpha+o(1)) and E_K=K^(-2+delta+o(1))
  positive. Choose one side among a,b,c-a,c-b. The number
  of integer shapes 0<a<b<c<=CK with that side <=L and
  abs(1-lambda^a-lambda^b+lambda^c)<=E_K is at most
  L K^(max(delta,t)+o(1)), with t the minimum of 3/8,
  alpha, (1+alpha)/4 if 1/3<=alpha<=1/2, and
  13(1+alpha)/55 if 47/100<=alpha<=29/50.
  The bound with t=alpha needs neither analytic input.
  [map: real exponential labels]
status: proved
tier: 0
depends_on: [L15668, L15881, L15895]
created: 2026-12-27T03:53:13Z
updated: 2026-12-27T03:53:13Z
---

# theory/g0_cycles/L15896_shapes_with_a_small_side

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15896_shapes_with_a_small_side/_proof|_proof]]: Take logarithms of two comparable gaps. Transform
their second moment and bound the nonzero shifts
by KH up to subpower factors, using two choices
of differencing lengths and a pointwise continuation.

[[theory/g0_cycles/L15896_shapes_with_a_small_side/evidence/_index|evidence/]]: Evaluate the four and three vertices in the two
parameter polygons. Check the finer scales and
the identities at stationary points.

***

**Counting only nonzero shifts gives a bound proportional
to the allowed side length at every power scale.**

## Statement

Assume [[../library/bourgain_2017_decoupling_exponential_sums_riemann_zeta/theorem_4|Bourgain's Theorem 4]]
uniformly for smooth normalized real phases on
$[1/2,1]$ with common positive lower bounds on the
magnitudes of derivatives two through four and common
upper bounds in each fixed order after subtracting
constants. Assume also
[[../library/robert_sargos_2003_third_derivative_test/theorem_1|Robert and Sargos, Theorem 1]].

Let integers $K\to\infty$ and put $\lambda=2^{1/K}$.
Fix $C>0$, $0\le\alpha\le1$, and $0\le\delta<1$.
Let $L=K^{\alpha+o(1)}$ and $E_K=K^{-2+\delta+o(1)}$
be positive. Choose one side $u$ from $a,b,c-a,c-b$.
The number of integer shapes
$$
      0<a<b<c\le CK,\qquad u\le L,\qquad
                   |1-\lambda^a-\lambda^b+\lambda^c|\le E_K
$$
is at most
$$
                          L K^{\max(\delta,t)+o(1)}
$$
for every applicable row of the table.

| Range of $\alpha$ | $t$ |
| --- | ---: |
| $[0,1]$ | $3/8$ |
| $[0,1]$ | $\alpha$ |
| $[1/3,1/2]$ | $(1+\alpha)/4$ |
| $[47/100,29/50]$ | $13(1+\alpha)/55$ |

The direct bound with $t=\alpha$ requires neither
analytic hypothesis.

## What it says

At $\alpha=1/2$ one may take $t=39/110$.
The count can use the smaller entries since all
the estimates concern the same initial segment.
The error width contributes the separate exponent
$\delta$, including when several integer choices of
$b$ remain for one pair of gaps.

## What it does not give

The restriction starts at zero. The proof does not
give all these scales for an interval centered at an
arbitrary side length. The bound counts distinct
shapes and imposes no restriction on the number of
times each shape is realized.

## What was on file and what is new

L15883 restricts two coordinates. L15895 restricts one
side at any center through $\kappa=3/8$ at radius
$13/8$. The [proof](_proof.md) here turns the initial
segment into a second moment by taking logarithms of
two comparable gaps. Removing the zero shift allows
a bound of order $KH$ up to subpower factors even
when this is smaller than the squared dual length.

**The search behind "new".** On 2026-12-27 a targeted
comparison covered the ledger, cycle theory and
research, the frontiers, and related claim drafts.
Terms included one restricted side, short-side
estimate, mixed fourth moment, initial segment of
gaps, and $13/55$. No literature priority search
was made.

## Standing

Proved, tier 0, under the stated inputs for the analytic
rows. A GPT-6 working argument supplied the reduction
and two polygons. An independent GPT-6 reader distinct
from the writer and card author checked the source
reduction, the need for the stronger mean, and the
arithmetic conditional on the analytic estimates. The
GPT-6 card author derived the argument including the
bound over nonzero shifts and the finer shells. This
was a source reading. No independent verification
record is filed.

**Dependency roles.** [[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_index|L15668]]
supplies the derivative test, transform, and selected
mean in (2), (3), and (10) of its proof.
[[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_index|L15881]] gives the second transform
and the completion argument on translated blocks.
[[theory/g0_cycles/L15895_shapes_with_one_restricted_side/_index|L15895]] gives the twisted
correlation estimate in (2) of its proof for the
larger shifts. [[../library/bourgain_2017_decoupling_exponential_sums_riemann_zeta/theorem_4|Bourgain's Theorem 4]]
bounds the second transform at scale $X$ and phase
size $KH=MX$ in Sections 3 and 4.
[[../library/robert_sargos_2003_third_derivative_test/theorem_1|Robert and Sargos, Theorem 1]]
bounds the auxiliary mean on each band in Section 3.
Both published statements are checked in the library.
We assume the indicated uniformity in Bourgain's
bound. The published proofs are not rederived here.

## How to verify

In the [proof](_proof.md) check both frequencies in
the first transform, the factor $H$ in (4), and the
use of $\sigma$ alone in (8). The
[[theory/g0_cycles/L15896_shapes_with_a_small_side/evidence/_index|rational checks]]
cover both polygons, both finer ranges, and the
stationary identities.

## Roadmap

The table holds under the stated inputs. The proof
uses the $13/8$ frequency threshold in its all-scale
estimate. Increasing that threshold would require a
corresponding off-diagonal bound.
