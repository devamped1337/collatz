---
name: theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps
desc: |
  At each positive threshold only finitely many affine images
  of the tilted ternary offset share that much mass with it.
  The first n gaps have bounded total conditional entropy given
  n trits. The estimate gives no rate for the affine limit.
tags: []
sources: []
id: L15539
statement: |
  Take independent positive integer gaps g_i with mass 3/4^r
  at r>=1. Put G_i=g_1+...+g_i, Z=sum_(i>=1) 3^(i-1)2^(-G_i)
  in Z_3 and nu=law(Z). With entropy in nats,
  H(g_1,...,g_n | Z mod 3^n)=sum_(i=1)^n H(g_1 | Z mod 3^i)
  is bounded uniformly in n>=1. For phi(z)=a+bz on Q_3 with
  b nonzero let M(phi) be the mass of the largest common
  submeasure of nu and phi_*nu. Then M(phi) tends to zero
  as (a,b) tends to (0,1) off (0,1) in Q_3^2. For every
  epsilon>0 the set of phi with M(phi)>=epsilon is finite.
  [map: tilted Syracuse offset]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T11:46:42Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_proof|_proof]]: A fractional moment controls the cost of retaining the
integer part of a scaled numerator. Predict most of a prefix,
average the residual translation over a valuation shell,
and compare pairs in a converging sequence of affine maps.

[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/evidence/_index|evidence/]]: Check prefix decoding, the carry bounds at fixed excess,
and the exact multiplicities of powers of two on ternary shells.

***

**Only finitely many affine maps can keep a prescribed
positive amount of the ternary law in common.**

## Statement

Let $g_i$ be independent gaps with probabilities
$p_r=3\cdot4^{-r}$ at integers $r\ge1$. Write
$$
 G_i=\sum_{h=1}^i g_h,\qquad
 Z=\sum_{i\ge1}3^{i-1}2^{-G_i},\qquad
 \nu=\mathcal L(Z),\qquad R_n=Z\bmod 3^n.
$$
The series converges in $\mathbb Z_3$. For $V_n=(g_1,\ldots,g_n)$
and Shannon entropy in nats,
$$
 H(V_n\mid R_n)=\sum_{i=1}^n H(g_1\mid R_i)=O(1).
 \tag{1}
$$
For $a,b\in\mathbb Q_3$, $b\ne0$, write $\phi(z)=a+bz$.
Let $M(\phi)$ be the mass of the largest common submeasure
of $\nu$ and its image $\phi_*\nu$. Equivalently this is
one minus their total variation distance, with distance
defined as the supremum over Borel sets. Then
$$
 \lim_{\substack{(a,b)\to(0,1)\\(a,b)\ne(0,1)}}M(\phi)=0
 \tag{2}
$$
in the ternary topology. For every $\epsilon>0$,
$$
 \#\{\phi:M(\phi)\ge\epsilon\}<\infty.
 \tag{3}
$$

## What it says

The error in predicting the first $n-L$ gaps from $n$ trits
tends to zero as $L$ grows, uniformly in $n>L$. This permits
a comparison near the identity. For instance the laws of
$Z$ and $Z+(3/2)^N/4$ agree through $N$ trits. Their
common mass is positive for every $N$ and tends to zero.
Indeed the gap pairs $(1,2)$ and $(2,1)$ give maps
$(7+9z)/8$ and $(5+9z)/8$. Prepending $N$ ones to
both multiplies their difference by $(3/2)^N$. Thus the
translation matches two prefixes of equal probability
$(3/4)^N\cdot9/64$.

## What it does not give

The bound concerns the **mean** uncertainty over trit
records. It does not bound the entropy at every residue
separately. There is no quantitative bound here on the
number of maps in (3) or the speed of (2).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
computes entropy rates. Here the entropy per gap in bits
is $8/3-\log_2 3<\log_2 3$, so its conditional rate is zero.
Equation (1) bounds the whole conditional entropy.
[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903]]
bounds the entropy for a particular family of residues,
those of $-1$. The
[[research/models_computation/tao_power_rate/fixed_ternary_addresses|fixed address argument]]
and [[theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_index|L14451]]
give sharper pointwise mass limits for a range of gap laws.
The proof below derives just the needed bounds at this bias.

[[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389]]
bounds a moment of affinity over affine permutations of
**binary** residue classes. Here the common mass is taken on
the ternary field. Finiteness will restrict the possible maps
left after removing pairs of prefixes in the
[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_index|affine classification]].

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library Markdown were searched for
conditional and bounded entropy, gap recovery, ternary records
and addresses, affine overlaps and images, Hellinger affinity,
common mass and submeasures, and forms of $3/4^r$, $3/4^a$,
and $3\cdot4^{-g}$. This search found no such finiteness
statement for the ternary law. No outside search was made.

## Standing

Tier 0. An Astra writer supplied the argument on prediction
and affine overlap. A separate Astra reader, independent of
the writer and the card author, checked the entropy sum,
the fixed-address bounds, the order of limits in the shell
average, and the compactness argument. The Astra card author
read the entire working text and derived (1) through (3),
including the uniform mixing step at each fixed precision.
No independent verification record is filed.

**Dependency roles.** The proof uses no other claim. The
results above are comparisons.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_proof|proof]]
check the duration cost with the integer part fixed, the
use of the same predictor on both sides, and the order in
which the four cutoffs are taken. The
[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/evidence/_index|finite checks]]
test the decoding data, counts at fixed excess, and unit
multiplication on the residue shells.

## Roadmap

Equations (1) through (3) need no further input. To determine
which maps have positive common mass, the
[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_proof|classification argument]]
uses (3) twice at different prefix depths.
