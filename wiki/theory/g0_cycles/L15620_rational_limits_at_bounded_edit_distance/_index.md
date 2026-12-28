---
name: theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance
desc: |
  A bounded number of edits forces every limiting normalized cost to
  be positive and rational. At each fixed distance the degree that
  survives cancellation also limits the number of independent
  positions.
tags: []
sources: []
id: L15620
statement: |
  For shortcut T on rationals of odd denominator, count cycles of
  either sign up to rotation, of least period n. The branches for even
  and odd reduced numerator are x/2 and (3x+1)/2. Fix a mixed binary
  word B with primitive root U of length l and fraction h of ones. Let
  b be the reduced positive denominator, d the minimum number of
  single-letter insertions, deletions and substitutions from a
  rotation of the departure word to B^j for j>=0. Use natural logs,
  beta=max(ln 2,h ln 3), C=d ln(b)/n. Fix d=d0. Every limit of
  Z=C/beta along a subsequence with n tending to infinity is positive
  and rational. For fixed tau>=1 and eta(n)>0 tending to zero the
  number with this distance and |Z-tau|<=eta is
  O_(B,d0,tau)(n^(floor(tau)-1)) for all sufficiently large n. There
  is no weight restriction. Assume Levin Theorem 3.2 outside S.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15512, L15600]
created: 2026-12-26T19:34:30Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_proof|_proof]]: Reduce the one-lap polynomial over a lattice of exponents, then
charge each surviving residue class to a distinct edit.

[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/evidence/_index|evidence/]]: Check the support and degree inequality for cyclic recurrences over
the field with 61 elements.

***

**A bounded number of edits forces every limiting normalized cost to
be positive and rational.**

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

Fix $d=d_0$. Every subsequential limit of $Z=C/\beta$ as
$n\to\infty$ is positive and rational. For fixed $\tau\ge1$ and
$\eta(n)>0$ tending to zero, the number of cycles at this distance
with $|Z-\tau|\le\eta$ is
$$
 O_{B,d_0,\tau}(n^{\lfloor\tau\rfloor-1})
$$
for all sufficiently large $n$, without specifying the odd fraction.

## What it says

On a subsequence the normalized cost approaches $d_0 e/t$, where $t$
is the exponent of a binomial for one lap and $e$ is its degree
after cancellation. The number of free exponents left in the state
is at most this limit.

## What it does not give

The estimate gives neither an existence criterion for each rational
limit nor a uniform constant as the distance grows.

## What was on file and what is new

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
gives a positive exponential rate for the denominator at bounded
distance. The further restriction here concerns the rationality of
that rate relative to the comparison word and the multiplicity of
cycles near a given rate.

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
gives the elementary bounded-distance denominator estimate and the
contracting orientation.
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]]
gives the local tiling argument locating single letters near edit
marks.

The proof also takes
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin’s Theorem 3.2 outside the fixed places]]
as an input for the logarithmic common divisor. This use needs only
the elementary parts of the two cycle references.

## How to verify

Read
[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_proof|the proof]].
Check that different occupied coefficient positions force distinct
marks, even when the odd fraction varies. See the
[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/evidence/_index|finite checks]]
for the command and coverage.

## Roadmap

The bounded case and the growing case meet in
[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/_index|the count without a distance restriction]].
