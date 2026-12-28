---
name: theory/g0_cycles/L15613_alternating_edits_and_cycle_counts
desc: |
  Alternating insertions and deletions give a cost interval for every
  even counting exponent. This applies to 001 and to periodic
  comparison words containing both 00 and 101. The cost and distance
  windows are simultaneous.
tags: []
sources: []
id: L15613
statement: |
  For shortcut T on rationals of odd denominator, count cycles of
  either sign up to rotation, of least period n. The branches for even
  and odd reduced numerator are x/2 and (3x+1)/2. Fix a mixed binary
  word B with primitive root U of length l and fraction h of ones. Let
  b be the reduced positive denominator, d the minimum number of
  single-letter insertions, deletions and substitutions from a
  rotation of the departure word to B^j for j>=0. Use natural logs,
  beta=max(ln 2,h ln 3), C=d ln(b)/n. Suppose B=001 or its periodic
  extension contains 00 and 101. Set T_i=beta(1+sqrt(i))^2. Fix an
  even integer j>=2. For fixed t>=T_j let nu=2 at equality and 1
  otherwise. Take 0<alpha<1 and 0<s<nu(ln 3-1) fixed. With H=(ln
  n)^alpha restrict to H/ln H <= ln d <= H and |C-t|<=H^(-s). For
  almost all multiples of 2l the count is at least n^(j-o(1)), and for
  T_j<=t<T_(j+1) it is n^(j+o(1)). Both statements also hold with the
  fraction of ones restricted to h. Density is relative for each fixed
  positive slack in the exponent. Assume the finite-place rational
  Subspace Theorem in dimension at least two, Levin Theorem 3.2
  outside S and Evertse-Schlickewei-Schmidt Theorem 1.1 as in L15512.
  Assume Dusart Theorem 6.10 and Ford-Green-Koukoulopoulos Lemma 2.2
  as in L15610.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15601, L15610]
created: 2026-12-26T19:34:30Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15613_alternating_edits_and_cycle_counts

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_proof|_proof]]: Insertions and deletions give the same affine increments in two
phases. Local mismatches certify primitivity, edit distance and
multiplicity.

[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/evidence/_index|evidence/]]: Check the two phase formulas, least periods and edit witnesses on
001 and six words containing the required patterns.

***

**Alternating insertions and deletions give a cost interval for
every even counting exponent.**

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

Suppose $B=001$ or its periodic extension contains both $00$ and
$101$. Write $T_i=\beta(1+\sqrt i)^2$ and fix an even integer
$j\ge2$.

Fix $t\ge T_j$. Put $\nu=2$ at equality and $\nu=1$ above it. Fix
$0<\alpha<1$ and $0<s<\nu(\log3-1)$. Write $H=(\log n)^\alpha$ and
count only cycles satisfying
$$
H/\log H\le\log d\le H,\qquad |C-t|\le H^{-s}.
$$
Each bound with any fixed positive slack in the exponent holds
outside a set of relative density zero among the indicated
multiples.

For almost every multiple of $2l$ there are at least $n^{j-o(1)}$
cycles. For $T_j\le t<T_{j+1}$ there are $n^{j+o(1)}$. Both bounds
also hold if the count is restricted to cycles with fraction of ones
exactly $h$.

## What it says

For $001$ and $j=2$ the interval in units of $\beta$ starts at
$3+2\sqrt2$ and ends just below $4+2\sqrt3$. The second schedule
uses different edits according to the current phase of the first,
yet the affine increments agree.

## What it does not give

The proof uses a fixed comparison word. It gives no matching lower
bound on every multiple and does not cover arbitrary target
sequences.

## What was on file and what is new

The exchanges in
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|the proof of L14456]]
preserve length and weight. Here an individual change can shift the
phase. Alternation replaces one periodic denominator by a sum of
powers and makes one change per occurrence on the first schedule
sufficient.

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
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|L15601]]
bounds the count from above in each dyadic interval.
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]]
supplies odd coprime factors at a shifted target so that doubling
one gives the required even factor.

For the divisor pairs use
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_6_10|Dusart’s Theorem 6.10 on prime reciprocals]]
and
[[../library/ford_green_koukoulopoulos_2023_equal_sums_in_random_sets/lemma_2_2|Lemma 2.2 of Ford, Green, and Koukoulopoulos]]
in the ranges given in
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]].
The estimates are inputs. This use does not verify their proofs. The
upper estimate uses the sparse inputs through the state count.

## How to verify

Read
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_proof|the proof]].
Compare the two increment formulas phase by phase and check that the
mismatches force both the least period and the cost. See the
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/evidence/_index|finite checks]]
for the command and coverage.

## Roadmap

For irrational targets
[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/_index|L15621]]
removes the distance restriction by controlling the remaining
distances separately.
