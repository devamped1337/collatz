---
name: theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals
desc: |
  Two schedules give exact exponents three, four and five in three
  intervals of edit cost. For every fixed mixed comparison word these
  counts hold at almost every multiple of the primitive root length in
  a growing distance window.
tags: []
sources: []
id: L15612
statement: |
  For shortcut T on rationals of odd denominator, count cycles of
  either sign up to rotation, of least period n. The branches for even
  and odd reduced numerator are x/2 and (3x+1)/2. Fix a mixed binary
  word B with primitive root U of length l and fraction h of ones. Let
  b be the reduced positive denominator, d the minimum number of
  single-letter insertions, deletions and substitutions from a
  rotation of the departure word to B^j for j>=0. Use natural logs,
  beta=max(ln 2,h ln 3), C=d ln(b)/n. For fixed integer j>=2 put
  T_j=beta(sqrt(j)+sqrt(2))^2 and U_j=beta(sqrt(j+2)+1)^2. For fixed
  t>=T_j let nu=2 at equality and 1 otherwise. Take 0<alpha<1 and
  0<s<nu(ln 3-1) fixed. With H=(ln n)^alpha restrict to H/ln H <= ln d
  <= H and |C-t|<=H^(-s). For almost every multiple of l the count is
  at least n^(j+1-o(1)). If T_j<=t<U_j, the count is n^(j+1+o(1)). The
  latter intervals are nonempty exactly for j=2,3,4. Density is
  relative for each fixed positive slack in the exponent. Assume the
  finite-place rational Subspace Theorem in dimension at least two,
  Levin Theorem 3.2 outside S and Evertse-Schlickewei-Schmidt Theorem
  1.1 as in L15512. Assume Dusart Theorem 6.10 and
  Ford-Green-Koukoulopoulos Lemma 2.2 as in L15610.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15601, L15610]
created: 2026-12-26T19:34:30Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/_proof|_proof]]: Separated changes in two schedules give many distinct primitive
words. A coset bound supplies the matching upper estimates in three
intervals.

[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/evidence/_index|evidence/]]: Check separated changes, denominator intersections, edit witnesses
and eight distinct placements per case.

***

**Two schedules give exact exponents three, four and five in three
intervals of edit cost.**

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

For fixed integer $j\ge2$ put
$$
 T_j=\beta(\sqrt j+\sqrt2)^2,\qquad U_j=\beta(\sqrt{j+2}+1)^2.
$$
Fix $t\ge T_j$. Put $\nu=2$ at equality and $\nu=1$ above it. Fix
$0<\alpha<1$ and $0<s<\nu(\log3-1)$. Write $H=(\log n)^\alpha$ and
count only cycles satisfying
$$
H/\log H\le\log d\le H,\qquad |C-t|\le H^{-s}.
$$
Each bound with any fixed positive slack in the exponent holds
outside a set of relative density zero among the indicated
multiples.

For almost every multiple of $l$ the count is at least
$n^{j+1-o(1)}$. If $T_j\le t<U_j$ it is $n^{j+1+o(1)}$. These
intervals are nonempty exactly for $j=2,3,4$.

## What it says

At $8\beta\le t<9\beta$ the exponent is three. There are four freely
placed changes in the two schedules. Division by the period accounts
for the passage from words to cycles.

## What it does not give

The upper bound uses the growing distance window. No assertion is
made about matching exponents in the gaps.

## What was on file and what is new

[[theory/g0_cycles/L15611_edit_costs_at_typical_periods/_index|L15611]]
varies one offset. Here both schedules keep their period while
several positions vary independently.
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|L15601]]
limits the number of states at the resulting costs.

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
gives the upper bound on each dyadic range.
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]]
selects two coprime factors at the prescribed ratio.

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
[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/_proof|the proof]].
Check that the disjoint changes each preserve length and weight in
total and that the edit witnesses survive a rotation. See the
[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/evidence/_index|finite checks]]
for the command and coverage.

## Roadmap

The
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_index|alternating construction]]
reduces the number of edits on the first schedule for comparison
words with two prescribed patterns.
