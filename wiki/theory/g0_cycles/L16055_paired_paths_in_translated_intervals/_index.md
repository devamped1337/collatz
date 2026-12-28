---
name: theory/g0_cycles/L16055_paired_paths_in_translated_intervals
desc: |
  In an interval of length X the number of positive odd starts
  admitting a long string of paired blocks is O(X^(31/160)),
  uniformly in the location, on the rational Subspace Theorem.
  With a separate logarithm bound this forces a power of the
  block count in the odd spread of paired cycles.
tags: []
sources:
  - Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums, JTNB 17 (2005), p. 741, Subspace Theorem
id: L16055
statement: |
  On odd positive integers let S(x)=(3x+1)/2^e(x), e(x)=v_2(3x+1).
  A paired path has successive exponents in blocks 22, 122, 1122.
  Assume the finite-place rational Subspace Theorem in dimension two.
  For real X>=2, in any interval of length X at most O(X^(31/160))
  positive odd starts admit 20000 ceil(log_2 X)+1 paired blocks.
  The same count holds for the union of all forward-infinite paired
  starts and for the distinct boundary values of any one finite
  paired path. Any B>=2 distinct boundary values on one such path
  have range at least a constant times B^(160/31). This applies
  in particular to B successive block starts on an escape or the
  B block starts in one paired least lap of a cycle.
  On a cycle of this type with B>=2 and minimum and maximum odd
  sites u,v, assume also L14700(a) with its stated inputs. Then
  u << B^(12640/2451) and v/u >> B^(320/75981).
  Constants are absolute and ineffective. [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L14700]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16055_paired_paths_in_translated_intervals

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16055_paired_paths_in_translated_intervals/_proof|_proof]]: Bound fourth moments of rational block translations at four
relative 3-adic valuations. Separate short binary projections
by the Subspace Theorem and iterate on interval length after
any large contraction.

[[theory/g0_cycles/L16055_paired_paths_in_translated_intervals/evidence/_index|evidence/]]: Check the fourth moment inequalities and the cost of each
piece with rational bounds, then recover ordinary odd paths
from the sum of their four phases.

***

**A paired cycle requires an odd range growing faster than
the fifth power of its block count.**

## Statement

For positive odd integers let $S(x)=(3x+1)/2^{e(x)}$ with
$e(x)=v_2(3x+1)$. A paired path reads the exponents in
blocks $22,122,1122$. Its boundaries are the initial value
and the outputs after complete blocks.

Assume the finite-place rational Subspace Theorem in dimension
two. Take $X\ge2$. In any real interval of length $X$ there
are $O(X^{31/160})$ positive odd starts whose next
$20000\lceil\log_2 X\rceil+1$ blocks are paired. This bounds
the count in the interval for all starts admitting infinitely
many consecutive paired blocks. The same order bounds the
number of distinct boundaries there on any single finite
paired path, regardless of length.

Any $B\ge2$ distinct boundaries on such a path have range
$\gg B^{160/31}$. This includes any $B$ consecutive block
starts on a paired escape and all $B$ block starts on a
cycle with a least lap partitioned into paired blocks.
On such cycles, write $u,v$ for the least and greatest odd
sites. Assuming also L14700(a) on its stated inputs,
$$
 u\ll B^{12640/2451},\qquad v/u\gg B^{320/75981}.
$$
All constants are absolute and ineffective.

## What it says

The interval may be far above its length. Grouping the
initial contractions by slope keeps the image lengths
uniform. On the remaining paths four pieces determine a
sum of binary residues. We bound the sum of squared
difference counts using the last letters
and their residues modulo nine and 27.

## What it does not give

Even an infinite paired path could meet the bound if its
values grow sufficiently fast. The estimate gives no
effective cutoff and makes no assertion for arbitrary
strings of exponents one and two.

## What was on file and what is new

L13058 proves a lower bound of order
$B^{\log 2/\log(5/4)}$ for the paired cycle range in
block coordinates. L13062 gives the block coordinate
and its two congruences. L13712(c) counts periodic points
up to a height with arbitrary exponents one and two.
The four pieces here use the more restricted grammar
and give a smaller counting exponent even on translated
intervals and finite paths.

**The search behind "new".** The comparison covers
paired blocks, fourth moments, translated intervals,
and the exponent $31/160$ in the ledger, theory and
research indexes, research text, and library cards.
It makes no external priority claim. The cited
Subspace Theorem was checked as an input only.

## Standing

Author-recorded at tier 0. The GPT-6 card author read the
working argument on paired paths and derived the fourth
moment recursion, the projection bound, the induction
on length, and the cycle estimates. The numerical checks
are author checks.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** Schlickewei's
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem as stated by Corvaja and Zannier on page 741]]
is used in Section 4 with two variables at infinity, two,
and three. The library records claims checked. The theorem
is assumed here. Only the final bounds on $u$ and $v/u$
also use
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)'s lower bound on the logarithmic gap]]
at the total halving and odd counts, including its prime,
continued fraction, and finite computation inputs.

## How to verify

In the [proof](_proof.md), check the choice of a single
letter at relative valuation one, the order of induction
in (1), and the nonzero slope in the separation argument.
The [finite checks](evidence/_index.md) verify the four
rows and reconstruct starts from the four phases.

## Roadmap

The counting argument is complete on the indicated inputs.
To use it for exclusion would require further control of
large excursions in the
[[research/g0_cycles/paired_input_cylinders/_index|paired positive-cycle problem]].
