---
name: theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs
desc: |
  A fourth moment for the exact rank progression
  bounds signed triples with a prescribed target
  and shapes with two prescribed side intervals.
  Label errors of order K cap the usable frequency.
tags: []
sources: []
id: L15883
statement: |
  Let integers K tend to infinity, fix 7/3<=beta<=3,
  m=K^(beta+o(1)) positive, and take integer ranks
  in [0,N], N=o(K). For fixed kappa,d as below put
  J=3-min(d,beta-1)-2 kappa and x_j=2^(j/K).
  (a) For real labels Y_j=Z x_j+O(K) uniformly with
  positive Z comparable to m, any three signs +/-1
  and real target T, the number of ordered triples
  in a given subinterval of length O(K^(1-kappa))
  with abs(sum_i sign_i Y_(j_i)-T)<=C K is at most
  K^(J+o(1)). (b) The number of ordered shapes (0,a,b,c)
  in the rank range with a,b in two given intervals
  of length O(K^(1-kappa)) and abs(1-x_a-x_b+x_c)<=C K/m
  is at most K^(J+o(1)). Constants in the hypotheses
  including C>0 are fixed. Use kappa=0,d=1301/801
  unconditionally. Assuming Bourgain Theorem 4 uniformly
  as in L15881, use kappa=0,d=785/482 or
  0<=kappa<=1/250,d=57/35-11 kappa/35. Assuming also
  Robert and Sargos Theorem 1 as in L15882, use
  1/250<=kappa<=3/100,d=57/35-4 kappa/9.
  [map: real exponential labels]
status: proved
tier: 0
depends_on: [L15668, L15881, L15882]
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_proof|_proof]]: Transfer the label relation to the exact progression,
shift all four indices, and count by a triangular
frequency weight and the four interval moments.

[[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/evidence/_index|evidence/]]: Test all signs and the two translations on finite
arcs. Enclose each exponential value by integer
powers and count the distinct images.

***

**A signed triple target on a short rank arc costs one
fourth moment of the exact progression. The same bound
counts shapes with two sides restricted.**

## Statement

Take integers $K\to\infty$, fixed $7/3\le\beta\le3$,
$m=K^{\beta+o(1)}>0$, and ranks $0\le j\le N$ integral
with $N=o(K)$. Set
$$
  x_j=2^{j/K},\qquad P=K^{-\kappa},\qquad
                J=3-\min(d,\beta-1)-2\kappa .
$$
The following two counts are at most $K^{J+o(1)}$.
All implied constants in the hypotheses and $C>0$
are fixed. The bounds are uniform in the indicated
intervals, signs, and target.

**(a) Signed triples.** Take real labels
$Y_j=Zx_j+O(K)$ uniformly, with $Z\asymp m$ positive.
Fix any $\epsilon_1,\epsilon_2,\epsilon_3\in\{-1,1\}$
and real $T$. Count the ordered triples in any given
subinterval of length $O(KP)$ satisfying
$$
       \left|\sum_{i=1}^3\epsilon_iY_{j_i}-T\right|\le CK .
$$

**(b) Shapes.** Count ordered shapes $(0,a,b,c)$
with all offsets in $[0,N]$, $a,b$ in two prescribed
intervals of length $O(KP)$, and
$$
             |1-x_a-x_b+x_c|\le CK/m .
$$
No distinctness condition is needed in either count.

Use the following rows. The last three require
Bourgain's Theorem 4 with the uniformity in L15881.
The last requires in addition the mean estimate of
Robert and Sargos, Theorem 1, in L15882.

| Fixed $\kappa$ | Radius exponent $d$ | Moment |
| --- | --- | --- |
| $0$ | $1301/801$ | L15668 |
| $0$ | $785/482$ | L15881 |
| $0\le\kappa\le1/250$ | $57/35-11\kappa/35$ | L15881 |
| $1/250\le\kappa\le3/100$ | $57/35-4\kappa/9$ | L15882 |

## What it says

For the longer full radius the exponent is
$\max(661/482,4-\beta)$. The term $4-\beta$ accounts
for the width forced by the label errors. For
$\kappa=0$ the allowed interval lengths impose no
further restriction on the arc.

For example, if the labels in (a) satisfy
$Y_r-Y_{r+a}-Y_{r+b}+Y_{r+c}=O(K)$ with all four ranks
in the arc, division by $Zx_r$ gives the strip in (b)
for a fixed enlarged constant. The count is of distinct
shapes across all such $r$.

## What it does not give

The bound on shapes leaves open how many translates
each shape admits. The argument neither imposes a
chronological order on the ranks nor proves a cycle
height hypothesis. It does not bound the fourth
moment of a perturbed progression at the same radius.

## What was on file and what is new

L15528 concerns ordered pairs realizing a prescribed
nonzero difference. L15668 bounds the fourth moment
of the exact progression. Here an extra coordinate
allows a signed target and common translations of
the comparison strip. Only the exact progression is
translated.

**The search behind "new".** On 2026-12-27 a targeted
comparison of the ledger, cycle theory and research,
the frontiers, and related claim drafts used signed
targets, signed triples, ordered shapes, repeated
differences, and the fourth moment exponents. This
compares the stated bounds only. No literature priority
search was made.

## Standing

Proved, tier 0, with the hypotheses in the table.
GPT-6 working arguments supplied both translations.
A separate GPT-6 reader independent of the writer and
card author checked the source arguments for both
counts. The GPT-6 card author derived the strip bounds,
interval localization, and weighted count for each
row. These are source readings and an author proof.
No independent verification record is filed.

**Dependency roles.** [[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_index|L15668]]
gives the full moment without external hypotheses.
[[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_index|L15881]] supplies the
longer radius and the intervals through $\kappa=1/250$.
[[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_index|L15882]] supplies the remaining
range. Bourgain's Theorem 4 and the mean of Robert
and Sargos enter only through those claims with the
conditions above. The moment proofs are taken as inputs.

## How to verify

In the [proof](_proof.md) check the lower bound on the
scaled target, the count of common shifts, and the
frequency cutoff. The [[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/evidence/_index|finite checks]]
test both translations using rigorous enclosures.

## Roadmap

The two counts follow at the stated radii. Lower bounds
on multiplicities would require separate information
about the number of configurations before translation.
