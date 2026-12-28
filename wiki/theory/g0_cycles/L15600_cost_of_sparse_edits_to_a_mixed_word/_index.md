---
name: theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word
desc: |
  When the edit distance grows sublinearly and tends to infinity, the
  limiting lower bound on cost is four times the baseline rate. The
  lower bound rises to nine times that rate above the square root
  scale. Constructions give upper examples at eight and eighteen.
tags: []
sources: []
id: L15600
statement: |
  For shortcut T on rationals of odd denominator, count cycles of
  either sign up to rotation, of least period n. The branches for even
  and odd reduced numerator are x/2 and (3x+1)/2. Fix a mixed binary
  word B with primitive root U of length l and fraction h of ones. Let
  b be the reduced positive denominator, d the minimum number of
  single-letter insertions, deletions and substitutions from a
  rotation of the departure word to B^j for j>=0. Use natural logs,
  beta=max(ln 2,h ln 3), C=d ln(b)/n. Along every sequence with n
  tending to infinity, d tending to infinity and d=o(n), liminf C>=4
  beta. If also d/sqrt(n) tends to infinity then liminf C>=9 beta. For
  each B some sequence in the first range has limsup C<=8 beta and
  some sequence in the second has limsup C<=18 beta. Over all
  primitive words at each n, liminf min (d+ln b)/sqrt(n)>=4
  sqrt(beta). Assume the finite-place rational Subspace Theorem in
  dimension at least two, Levin Theorem 3.2 outside S and
  Evertse-Schlickewei-Schmidt Theorem 1.1 as in L15512.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15512]
created: 2026-12-26T19:34:30Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof|_proof]]: A charge for each pole group bounds the edit cost. A cut estimate
uniform in the fixed scale excludes two groups above the square root
range. Independent swaps give the upper examples.

[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/evidence/_index|evidence/]]: Test two and three independent schedules of swaps, the returning
points, period, distance and denominator divisibility.

***

**When the edit distance grows sublinearly and tends to infinity,
the limiting lower bound on cost is four times the baseline rate.**

## Statement

Use natural logarithms and the shortcut map on rationals of odd
denominator. The map sends $x$ to $x/2$ for even reduced numerator
and to $(3x+1)/2$ for odd reduced numerator. Count cycles of either
sign up to rotation by least period $n$. The primitive binary
departure word $W$ records the parities. The reduced positive
denominator $b$ is constant on each cycle.

Fix a binary word $B$ containing both symbols. Its primitive root
$U$ has length $l$ and fraction $h$ of ones. Let $d$ be the minimum
number of single-letter insertions, deletions and substitutions
taking a rotation of $W$ to a power of $B$, allowing the empty
power. Write
$$
\beta=\max(\log 2,h\log3),\qquad C=d\log b/n.
$$

If $d\to\infty$ and $d=o(n)$, then $\liminf C\ge4\beta$. If also
$d/\sqrt n\to\infty$, then $\liminf C\ge9\beta$. For each $B$ there
is a sequence in the first regime with $\limsup C\le8\beta$, and one
in the second with $\limsup C\le18\beta$.

Over all primitive departure words of length $n$,
$$
 \liminf_{n\to\infty}\min_W\frac{d+\log b}{\sqrt n}\ge4\sqrt\beta.
$$

## What it says

Group the poles of the sparse expansion by lattice direction and
absolute value. Each group requires a positive share of the
available edits. Counting distant cuts forces at least two groups,
and at least three above the square root scale.

## What it does not give

The examples leave open the optimal constants in both regimes. The
comparison word is fixed and mixed.

## What was on file and what is new

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
gives an order bound on logarithmic denominator size.
[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|L15561]]
identifies lengths through comparable divisors. Here the leading
constant comes from counting different edits even when several
groups contribute to one coefficient.

The corpus search on 2026-12-26 covered the lemma ledger, theory,
research and library. Search terms included sparse edits, cycle
multiplicities, denominator cost, divisor ratios and signed sums.
This comparison makes no claim of priority outside the corpus.

## Standing

Author-recorded at tier 0. The Astra author adapted the proof from
the working paper. A separate Astra reader checked the argument in
the paper and its use of prior claims. This was a reading of the
argument, without an independent proof of all inputs. No
verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
supplies the sparse tiling, the reduced expansion, its evaluation,
the cut estimates, the projection at each pole and the zero
transverse slope.

The sparse argument uses
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the rational Subspace Theorem with finite places]]
in dimension at least two,
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin’s Theorem 3.2 outside the fixed places]]
and
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|the unit equation theorem of Evertse, Schlickewei, and Schmidt]]
(Theorem 1.1) with the hypotheses specified in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
The library records their statements. Their proofs are taken as
inputs. The upper examples use elementary disjoint transpositions.

## How to verify

Read
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof|the proof]].
Check that the order estimate has a constant independent of the
fixed cut scale and that the unit equation separates the
contributions to a single class. See the
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/evidence/_index|finite checks]]
for the command and coverage.

## Roadmap

The count of
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|possible states]]
uses every contributing coset. Determining the smallest achievable
cost would require sharper constructions or stronger restrictions on
the groups.
