---
name: theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile
desc: |
  For the K points 2^(j/K), the fourth moment of the
  normalized exponential sum is at most K^o(1) up to
  radius K^(1301/801), for each integer K. The estimate
  is asymptotic and concerns the exact progression.
tags: []
sources: []
id: L15668
statement: |
  For an integer K>=2 put e(x)=exp(2 pi i x) and
  P_K(t)=K^(-1) sum_(0<=j<K) e(t 2^(j/K)), where j
  is integral. For every real epsilon>0 there exists
  C_epsilon>0 such that for every such K,
  integral_(-K^(1301/801))^(K^(1301/801)) |P_K(t)|^4 dt
  <= C_epsilon K^epsilon. [map: none]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T23:16:11Z
updated: 2026-12-26T23:16:11Z
---

# theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_proof|_proof]]: Two changes of frequency reduce the fourth moment to
short correlations. Separate their large values by local
density. For the second mean, count primitive slopes
in two different pairs of variables.

[[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/evidence/_index|evidence/]]: Check the exponents of both mean estimates with
rational arithmetic. Enumerate small integer vectors
and test the two determinant divisibilities and
recovery of a primitive triple from its direction.

***

**The fourth moment for one geometric progression
has subpower growth through radius $K^{1301/801}$.**

## Statement

For each integer $K\ge2$ put
$$
      e(x)=\exp(2\pi i x),\qquad
      P_K(t)=\frac1K\sum_{j=0}^{K-1}e(t2^{j/K}).
$$
For every $\varepsilon>0$ there is a constant
$C_\varepsilon$ independent of $K$ such that
$$
       \int_{-K^{1301/801}}^{K^{1301/801}}
                 |P_K(t)|^4\,dt\le C_\varepsilon K^\varepsilon.
$$

## What it says

The bound holds at each denominator. For example, put
$B=K^{1301/801}$. Among the $K^4$ ordered quadruples of
indices, at most $O_\varepsilon(K^{4+\varepsilon}/B)$
have
$$
       |2^{a/K}+2^{b/K}-2^{c/K}-2^{d/K}|\le1/(2B).
$$
Indeed integrate against $(1-|t|/B)_+$ and expand.
Each quadruple contributes $B/K^4$ times the squared
sinc of $B$ times the signed difference, with
$\operatorname{sinc}(x)=\sin(\pi x)/(\pi x)$ extended
by one at zero. All contributions are nonnegative
and the squared sinc is at least $4/\pi^2$ on this
strip.

## What it does not give

There is no explicit numerical value of $C_\varepsilon$
here. The statement is for the unperturbed points.
It gives no estimate at the same radius for arbitrary
perturbations and no exclusion of a Collatz cycle.

## What was on file and what is new

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713(c1) and (c2)]]
give an explicit fourth-moment estimate at exponent
$311/194$ and an asymptotic one at $3503/2159$,
respectively. The latter uses published analytic inputs.
Its [[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_proof|second transform in (c2)]]
also produces the common logarithmic phase in the proof
here. The present exponent exceeds $3503/2159$ by
$2956/1729359$. The proof separates the large
correlations by the number of neighboring large
correlations. A second mean uses a count of primitive
directions, first fixing the outer indices, then
fixing the reduced inner indices.

**The search behind "new".** On 2026-12-26 the targeted
comparison used the claim ledger, the cycle theory and
research pages, the research frontiers, and the library
index and source names. Search terms included geometric
progression, fourth-moment radius, exponential rank
profile, $3503/2159$, $1301/801$, Robert–Sargos, and
Vandehey. This comparison concerns the stated bounds.
No literature priority search was made.

## Standing

Proved, tier 0. A GPT-6 working argument supplied the
two transforms, differencing with a prescribed index,
and the reduction to restricted means. The GPT-6 card
author developed the local density refinement, read
the source arguments in full, and derived all estimates
here, including the transform error and the count with
both indices free. A separate GPT-6 reader independent
of the working argument's writer and the card author
read both source arguments and checked Sections 1–6
of this proof, including the primitive directions and
the exponent ranges. This was a second reading. No
independent verification record is filed.

**Dependency roles.** The proof uses no other claim.
L13713 is a comparison. Section 1 proves the analytic
estimates, Section 2 counts the integer vectors, and
Section 3 proves both mean bounds. Sections 4–6 use
them for the progression. No external third derivative,
transform, or spacing theorem is assumed.

## How to verify

In the [proof](_proof.md), check the multiplicities of
the primitive directions in (6), the support factor
in (12), and the interpolation in (23)–(24).
The [[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/evidence/_index|finite checks]]
test the determinant identities and the exponent
comparisons.

## Roadmap

The stated moment estimate is proved. Its use for
integer rank labels requires separate control of the
error in approximating those labels by a progression.
