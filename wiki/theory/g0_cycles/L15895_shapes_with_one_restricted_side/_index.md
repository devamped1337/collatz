---
name: theory/g0_cycles/L15895_shapes_with_one_restricted_side
desc: |
  Restrict one opposite-sign side of an exponential
  shape to an interval of length O(K^(1-kappa)) at
  any center. A mixed fourth moment saves K^kappa
  in the shape count under the uniform Bourgain input.
tags: []
sources: []
id: L15895
statement: |
  Assume Bourgain's Theorem 4 (3.19) uniformly on the
  smooth normalized families specified in L15881.
  Let K tend to infinity through positive integers,
  lambda=2^(1/K), C>0, 0<=delta<1, 13/8<=d<=785/482,
  0<=kappa<=2-d fixed. For a positive width
  E_K=K^(-2+delta+o(1)), take ordered integer shapes
  0<a<b<c<=CK with abs(1-lambda^a-lambda^b+lambda^c)<=E_K.
  Choose one of a,b,c-a,c-b. Uniformly in real v, the
  number of shapes with that side within C K^(1-kappa)
  of v is at most K^(max(3-d,1+delta)-kappa+o(1)).
  [map: real exponential labels]
status: proved
tier: 0
depends_on: [L15668, L15881]
created: 2026-12-27T03:53:13Z
updated: 2026-12-27T03:53:13Z
---

# theory/g0_cycles/L15895_shapes_with_one_restricted_side

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15895_shapes_with_one_restricted_side/_proof|_proof]]: Use triangle weights to control twisted correlations
by untwisted ones at short shifts. Transform a mixed
fourth moment with one angular twist, then localize
one side by a nonnegative Fourier weight.

[[theory/g0_cycles/L15895_shapes_with_one_restricted_side/evidence/_index|evidence/]]: Check both triangle comparisons on fourth-root
sequences and the orientation and injectivity
for each permitted side on a finite grid.

***

**A single prescribed side interval at any center
saves its relative length in the shape count.**

## Statement

Assume Bourgain's Theorem 4 uniformly as in L15881,
with common positive lower bounds on the magnitudes
of the normalized derivatives of orders two through
four and common upper bounds in each fixed order
after removing constants.

Take integers $K\to\infty$, $\lambda=2^{1/K}$ and
fixed $C>0$, $0\le\delta<1$, $13/8\le d\le785/482$,
$0\le\kappa\le2-d$. Fix any positive sequence
$E_K=K^{-2+\delta+o(1)}$. Count integer shapes
$$
 0<a<b<c\le CK,\qquad
         |1-\lambda^a-\lambda^b+\lambda^c|\le E_K.
$$
Choose one side $u$ from $a,b,c-a,c-b$. Uniformly in
the real center $v$, the number with
$|u-v|\le CK^{1-\kappa}$ is at most
$$
                   K^{\max(3-d,1+\delta)-\kappa+o(1)} .
$$

## What it says

For $d=13/8$ the exponent is
$\max(11/8,1+\delta)-\kappa$ through $\kappa=3/8$.
For $d=785/482$ it is
$\max(661/482,1+\delta)-\kappa$ through $\kappa=179/482$.
The permitted distances join opposite signs in the
comparison. The center can vary with $K$.

## What it does not give

The estimate does not apply to the two equal-sign
distances $c$ and $b-a$. It counts shapes, independently
of how often each can occur. It gives no cycle exclusion.

## What was on file and what is new

L15883 treats two prescribed intervals for $a,b$ in
an arc of length $o(K)$. Here one side is restricted,
the other is free, and the arc may have length $CK$.
A twist on just two terms retains the saving through
the first change of frequency.

**The search behind "new".** On 2026-12-27 the targeted
comparison covered the claim ledger, cycle theory and
research, the research frontiers, and related claim
drafts. Terms included one restricted side, short-side
estimate, mixed fourth moment, and initial segment of
gaps. No literature priority search was made.

## Standing

Proved, tier 0, under the uniform input above. A GPT-6
working argument supplied the twisted correlations and
the mixed moment. An independent GPT-6 reader distinct
from the writer and card author checked that argument
assuming the restricted correlation estimate. The GPT-6
card author derived the transfer, including the extended
index range and both error terms. This was a source
reading. No independent verification record is filed.

**Dependency roles.** [[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_index|L15668]]
supplies the transform with endpoint error in its
proof, (3). [[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_index|L15881]]
supplies the restricted sum of correlation squares
in its proof, (2), with shortening parameter zero.
Bourgain's Theorem 4 enters through that estimate.
The library checked the published statement. Its
uniformity on the specified families is assumed.
The untwisted fourth moment alone is insufficient.

## How to verify

Check the two centered comparisons in Section 1 of the
[proof](_proof.md), the scale $K\alpha^2$ in Section 2,
and the orientation in Section 4. The
[[theory/g0_cycles/L15895_shapes_with_one_restricted_side/evidence/_index|exact tests]]
check the triangular weights and all four side choices.

## Roadmap

The stated range follows from the restricted mean. For
a window starting at zero the
[[theory/g0_cycles/L15896_shapes_with_a_small_side/_index|initial segment bound]] uses
a different mean away from the zero shift.
