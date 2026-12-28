---
name: theory/g0_cycles/L15513_balanced_edits_and_small_denominators
desc: |
  For every mixed comparison word, primitive examples at
  the same odd proportion attain log denominator of order
  n divided by the edit distance, even below square root
  distance. For each majority bit there are examples within
  logarithmic factors of the square root bound.
tags: []
sources: []
id: L15513
statement: |
  Use natural logs and the rational shortcut map of L15512.
  For a primitive departure word of length n with k ones put
  d=min(k,n-k) and let b be the positive reduced denominator of
  its returning state. Let d_B be the minimum number of single
  insertions, deletions, and substitutions from a rotation to any
  power of B including the empty word. For every fixed mixed B
  of length l and weight h, coprime integers 2<=p_1<p_2<=2p_1,
  and integer m>=2l+4 there is such a word with n=ml p_1 p_2,
  lk=hn, p_1+p_2-1<=d_B<=l((l+1)p_2+(l+2)p_1), and log b
  comparable with n/d_B as p_1 tends to infinity, with constants
  depending only on B. Thus d_B tends to infinity and is o(n),
  even o(sqrt n) for m tending to infinity. For either majority
  bit there are primitive words with n and d tending to infinity,
  d=o(n), d log b/n=O((log d)^3/(loglog d)^2), and
  d+log b=O(sqrt(n)(log n)^(3/2)/loglog n) simultaneously.
  The majority-zero sequence is positive and the majority-one
  sequence negative for all sufficiently large indices.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15512]
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15513_balanced_edits_and_small_denominators

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_proof|_proof]]: Independent slot changes give a sum of fixed points of
short words. Long runs locate the block boundaries or the
two periods and bound the distance even after rotation.

[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/evidence/_index|evidence/]]: Reconstruct the two families and test least period,
joint and separate fixed points, and divisibility.
A separate calculation minimizes the edit cost over
rotations and all target lengths in four small cases.

***

**Disjoint substitutions that preserve the number of ones give
primitive examples for every mixed comparison word where the
logarithmic denominator grows only as the mean edit spacing.**

## Statement

Use the rational shortcut map and the notation of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
A word $W$ records departure parities. Write $n$ for its length,
$k$ for its number of ones, $b$ for the positive reduced
denominator of its returning state, and $d=\min(k,n-k)$.
The cost $d_B$ minimizes single-letter substitutions, deletions,
and insertions from a rotation of $W$ to a power of $B$,
including the empty word. All words constructed are primitive.
Logarithms are natural.

**Mixed words.** Fix any binary $B$ of length $\ell$ and weight
$0<k(B)<\ell$. Let $p_1,p_2$ be coprime integers with
$2\le p_1<p_2\le2p_1$ and take any integer $m\ge2\ell+4$.
There are words with
$$
 n=m\ell p_1p_2,\qquad \ell k=k(B)n,\qquad
 p_1+p_2-1\le d_B\le\ell((\ell+1)p_2+(\ell+2)p_1).
$$
As $p_1\to\infty$ we have
$$
       d_B\asymp_B p_1,\qquad
       \log b\asymp_B n/d_B .
$$
In particular $d_B\to\infty$, $d_B=o(n)$, and even
$d_B=o(\sqrt n)$ if $m\to\infty$.

**Constant words.** For each majority bit there is a sequence
with $n\to\infty$, $d\to\infty$, $d=o(n)$, and simultaneously
$$
 \frac{d\log b}{n}\ll\frac{(\log d)^3}{(\log\log d)^2},
 \qquad
 d+\log b\ll\frac{\sqrt n(\log n)^{3/2}}{\log\log n}.
$$
The cycles are positive for majority zero and negative for
majority one along the respective sequences for large $n$.

## What it says

The discrepancy $|B|k-k(B)n$ in the first family is exactly
zero. Thus one cannot extend the divergent ratio for a single
majority bit to arbitrary mixed $B$, even for distances
smaller than every fixed multiple of $\sqrt n$.
The second family limits the possible rate in that divergent
ratio for either sign.

## What it does not give

The examples give no small denominator at nonzero discrepancy
from a mixed word. The constant-word upper estimates are
subsequential and need not be sharp. The examples do not give
integer cycles of growing period.

## What was on file and what is new

The [[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|superposition in L14456]]
uses disjoint exchanges at fixed length and weight. There
coprime block totals force a period to preserve block boundaries
and the multiplier is below one. Here long runs certify the
period for either sign without coprimality of the totals.
[[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143]]
uses two periods in positive odd-gap words, and
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061]]
combines positive rational block patterns. Here the long runs
also certify edit distance against every mixed comparison,
including after rotating and allowing insertions.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for superposing
periods, weight-preserving substitutions, sparse edits,
periodic comparisons, $d_B(W)$, minority counts, primitive
words, and reduced denominators. I found no general mixed
comparison with these edit estimates. There was no outside
literature search or priority check.

## Standing

Author-recorded at tier 0. An Astra writer supplied both
constructions in a working text. Two Astra readers checked
them independently of the writer and the Astra card author.
The card author read and derived both constructions, using
explicit slot widths, coprime periods for the mixed case,
and an elementary prime estimate. No independent verification
record is filed.

**Dependency roles.** [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
supplies the parity convention, the fixed point formula, and
the elementary lower bound for the first family. None of its
Diophantine inputs is used here. The proof derives the
superposition identity directly.

## How to verify

In the [[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_proof|proof]]
check the run lengths and their starts before applying the
period test. Then check that distinct surviving runs need
distinct edits even if the target length changes. The
[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/evidence/_index|finite examples]]
check actual returns, denominator divisibility, and small
edit minima.

## Roadmap

The gap between divergence and the polylogarithmic upper
order remains in the constant case. The majority-one
construction gives a subsequence for the
[[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/_index|primitive partition sum]].
