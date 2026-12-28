---
name: theory/g0_cycles/L15561_lengths_from_comparable_divisors
desc: |
  A bounded list of comparable divisors with least common multiple
  n characterizes lengths attaining both small edit distance to a
  mixed periodic word and small logarithmic denominator, up to a
  fixed length multiplier. The divisors need not be coprime.
tags: []
sources: []
id: L15561
statement: |
  Use primitive binary departure words W for shortcut T on
  rationals of odd denominator, either sign, as in L15512. Let
  k(W) count ones and b(W) be the reduced positive denominator
  of the returning state. Fix a binary word B of length l and
  weight h with 0<h<l. Let d_B minimize single-letter edit
  distance from a rotation of W to B^j for integers j>=0.
  Assume the inputs of L15512, the finite-place rational Subspace
  Theorem, Levin Theorem 3.2, and Evertse-Schlickewei-Schmidt
  Theorem 1.1. Along any sequence of integers n tending to
  infinity with real N>0, sqrt n=O(N) and N=o(n), the following
  are equivalent. (i) For some fixed positive integer A there
  are eventually primitive W of length An with d_B=O(n/N) and
  ln b(W)=O(N). (ii) Eventually n is the least common multiple
  of boundedly many divisors m_i of n, each comparable with N
  with uniform constants. In (i) necessarily l k(W)=hAn
  eventually, d_B is comparable with n/N and ln b(W) with N.
  If (ii) uses at most r divisors then (i) holds for every
  fixed multiple A of l at least l(1+sum_(i=1..r)(l+i)).
  The construction in this last implication is elementary.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15512]
created: 2026-12-26T12:08:24Z
updated: 2026-12-26T12:08:24Z
---

# theory/g0_cycles/L15561_lengths_from_comparable_divisors

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_proof|_proof]]: Intersect the periods of the sparse expansion with the
balanced determinant. Small intersections cost less than
the precision at regular cuts. For the converse use long
runs marking a separate slot for each divisor.

[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/evidence/_index|evidence/]]: Check the determinant intersections and their splits.
Reconstruct marked words with repeated and noncoprime
periods, and test their first returns and superposition.

***

**A sparse change to a mixed periodic word can have small
denominator only at lengths built from a bounded list of
comparable divisors. A fixed enlargement suffices in return.**

## Statement

Use $T(x)=x/2$ for even numerator and $(3x+1)/2$ for odd
numerator on rationals of odd denominator. For any nonempty
word $W$ of binary departure parities let $k(W)$ be its number
of ones and $b(W)$ the positive reduced denominator of the
returning state
$$
 x_W=\frac{\sum_{i:W_i=1} 2^i 3^{\sum_{j>i}W_j}}
               {2^{|W|}-3^{k(W)}}
$$
with indices from zero. Allow either sign. Take primitive words,
so the least cyclic period is the word length. Fix any mixed
binary word $B$ of length $\ell$ and weight $0<h<\ell$.
Write $d_B(W)$ for the minimum number of single-letter
insertions, deletions, and substitutions from a rotation of
$W$ to $B^j$ for any integer $j\ge0$.

Under the inputs of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]],
take any sequence of positive integers $n\to\infty$ and real
parameters $N>0$ with
$$
                 \sqrt n\ll N,\qquad N=o(n).
$$
The following properties of the sequence are equivalent.

1. For some fixed positive integer $A$, eventually there are
   primitive words $W$ of length $An$ with
   $d_B(W)\ll n/N$ and $\ln b(W)\ll N$.
2. Eventually $n$ is the least common multiple of a nonempty
   list of bounded length of divisors $m_i$ of $n$ with
   $m_i\asymp N$ uniformly.

In every family in part 1,
$$
 \ell k(W)=hAn\quad\text{eventually},\qquad
 d_B(W)\asymp n/N,\qquad \ln b(W)\asymp N .
$$
If part 2 holds with lists of size at most $r$, the construction
gives part 1 for any fixed multiple $A$ of $\ell$ with
$$
               A\ge\ell\left(1+\sum_{i=1}^r(\ell+i)\right).
$$
This construction and its two upper bounds need no external
theorems.

## What it says

Necessity applies also at $A=1$. For instance, if $n$ is a
prime power, some divisor in the list would have to equal $n$,
contradicting $N=o(n)$. More generally the same obstruction
works for a prime power times a bounded integer. At the other
extreme, take $n$ the product of three distinct comparable
primes $p_1,p_2,p_3$. The list $n/p_i$ works at $N=n^{2/3}$.
This allows the edit and logarithmic costs to have different
orders of growth.

## What it does not give

The construction does not prescribe the original length $n$
itself. The criterion treats a fixed mixed comparison word and
does not exclude general positive integer cycles. It gives no
effective lower threshold for the length in the necessity
argument.

## What was on file and what is new

[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_index|L15513]]
uses two coprime periods for examples with a mixed comparison.
The present construction allows any bounded list, including
periods with common factors. Its converse constrains the length
of every family at the two scales.
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|The exchanges in L14456]]
also preserve length and weight. Here the long runs identify
each of the periods even when the block totals have a common
factor.
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]]
gives lower bounds from repeats and position discrepancies
without this description of the lengths.

**The search behind "new".** On 2026-12-26 I searched the
ledger, theory, research, and library for sparse edits,
edit distance, fixed comparison words, $d_B(W)$, $n/d_B$,
superposition of periods, and least common multiples with
cycles and denominators. I found no equivalent characterization.
There was no outside literature search or priority check.

## Standing

Author-recorded at tier 0. An Astra writer gave the criterion
and an argument through an intermediate period in a working
text. An Astra reader independent of the writer and card author
read the full text, checked the comparison with the sparse
edit proof, and suggested retaining small factors in the
denominator estimate. The Astra card author read the whole
text and derived the argument here, intersecting directly
with the balanced determinant and using that suggestion.
The underlying sparse edit theorem was read at statement
depth and the cited steps of its proof were checked for this
use. It was not independently proved here. No verification
record is filed.

**Dependency roles.** [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
gives the elementary lower bound, the discrepancy restriction,
and the rational expansion. Its proof supplies the estimates
at translated cuts and the zero transverse slope. The necessity
argument thus assumes the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
for the height bounds,
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin's Theorem 3.2]]
for the common factors, and
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|Theorem 1.1 of Evertse, Schlickewei, and Schmidt]]
for the finite sets of ratios, all at the scope in L15512.
The library holds all three with claims checked and proofs
unverified. The construction uses only the elementary
relation between words and their fixed points.

## How to verify

Read the [[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_proof|proof]]
with particular attention to uniformity over the cuts and
the small factors in the denominator. The
[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/evidence/_index|finite checks]]
cover the determinant intersections and the simultaneous
schedules.

## Roadmap

At $N=\sqrt n$ even one comparable divisor gives the
[[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_index|upper count of exceptional lengths]].
The lower count uses the two-slot construction. A criterion
without the fixed enlargement would need to control placements
of the periodic changes at the original length.
