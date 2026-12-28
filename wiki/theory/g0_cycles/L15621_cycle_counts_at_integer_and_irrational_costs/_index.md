---
name: theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs
desc: |
  At each fixed integer target at least five, the count over all odd
  fractions has exponent one less than the target along every multiple
  of the comparison length. At certain fixed irrational targets the
  smaller matching exponent holds for almost every eligible period.
  The window shrinks around a positive normalized cost.
tags: []
sources: []
id: L15621
statement: |
  For shortcut T on rationals of odd denominator, count cycles of
  either sign up to rotation, of least period n. The branches for even
  and odd reduced numerator are x/2 and (3x+1)/2. Fix a mixed binary
  word B with primitive root U of length l and fraction h of ones. Let
  b be the reduced positive denominator, d the minimum number of
  single-letter insertions, deletions and substitutions from a
  rotation of the departure word to B^j for j>=0. Use natural logs,
  beta=max(ln 2,h ln 3), C=d ln(b)/n. Write Z=C/beta. Let N count
  |Z-tau|<=eta(n) with the fraction of ones fixed at h, and M the same
  count without that restriction. Let eta>0 tend to zero. For every
  fixed tau>=1, N<=n^(floor(tau)-1+o(1)). For irrational 0<tau<4, N is
  eventually zero. For irrational tau>=4,
  N<=n^(floor((sqrt(tau)-1)^2)+o(1)). All three bounds hold for M off
  a set of lengths of density zero, and at every sufficiently large
  length if the stated upper exponent is at least four. At fixed
  integer tau=k>=2 with ln(1/eta)=o(ln n), N=n^(k-1+o(1)) along
  multiples of |B|. The same holds for M for almost all such
  multiples, and for all sufficiently large such multiples if k>=5. If
  B=001 or its periodic extension contains 00 and 101, for fixed even
  j>=2, fixed irrational (1+sqrt(j))^2<=tau<(1+sqrt(j+1))^2 and
  eta=(ln n)^(-rho), 0<rho<ln 3-1, both counts are n^(j+o(1)) for
  almost every multiple of 2l. Almost every means relative density one
  for each fixed positive slack in the exponent. Assume the
  finite-place rational Subspace Theorem in dimension at least two,
  Levin Theorem 3.2 outside S and Evertse-Schlickewei-Schmidt Theorem
  1.1 as in L15512. Assume Dusart Theorem 6.10 and
  Ford-Green-Koukoulopoulos Lemma 2.2 as in L15610. The all-length
  extension at upper exponents >=4 assumes L14700(a) and the explicit
  entropy estimate of L15441 with their stated inputs.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15600, L15601, L15613, L15620, L14700, L15441]
created: 2026-12-26T19:34:30Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/_proof|_proof]]: Combine bounded-distance counts with a uniform state bound. A
logarithmic gap estimate controls bounded denominators for every
period at exponents at least four.

[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/evidence/_index|evidence/]]: Test exact prefix changes, denominator loss, first periods, edit
counts, rotation classes and the integer comparison for the entropy
exponent.

***

**At each fixed integer target at least five, the count over all odd
fractions has exponent one less than the target along every multiple
of the comparison length.**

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

Put $Z=C/\beta$. For fixed $\tau>0$ and $\eta=\eta(n)>0$ tending to
zero count $|Z-\tau|\le\eta$ without restricting $d$. Write $N_n$
for the count with fraction of ones exactly $h$ and $M_n$ for the
count with no restriction on that fraction.

For every $\tau\ge1$ one has $N_n\le n^{\lfloor\tau\rfloor-1+o(1)}$.
For irrational $0<\tau<4$ the count $N_n$ is eventually zero. For
irrational $\tau\ge4$,
$$
 N_n\le n^{\lfloor(\sqrt\tau-1)^2\rfloor+o(1)}.
$$
Each upper bound holds for $M_n$ outside a set of periods of density
zero. If the exponent in the given bound is at least four, that
bound holds for $M_n$ at every sufficiently large period.

For each fixed integer $\tau=k\ge2$ with $\log(1/\eta)=o(\log n)$,
$$
 N_n=n^{k-1+o(1)}\qquad (|B|\mid n).
$$
The same asymptotic holds for $M_n$ on almost every such multiple.
For $k\ge5$ it holds on all sufficiently large such multiples.

Suppose $B=001$ or the periodic extension of $B$ contains both $00$
and $101$. For fixed even $j\ge2$, fixed irrational $\tau$ with
$$
 (1+\sqrt j)^2\le\tau<(1+\sqrt{j+1})^2,
$$
and $\eta=(\log n)^{-\rho}$ with $0<\rho<\log3-1$, both counts are
$n^{j+o(1)}$ for almost every multiple of $2l$. Each density
assertion holds with any fixed positive slack in the exponent,
relative to the indicated progression.

## What it says

For $B=001$ and the stated logarithmic tolerance, the unrestricted
count at $6$ is $n^{5+o(1)}$ along multiples of three. At each fixed
irrational point of $(3+2\sqrt2,4+2\sqrt3)$ it is $n^{2+o(1)}$ for
almost every multiple of six. Bounded numbers of edits can
contribute at the integer target but cannot approach the irrational
one.

## What it does not give

The exceptional sets may depend on the target. The all-period upper
bound does not remove the density qualification from the irrational
lower construction. Integer cycles have $Z=0$, outside these
shrinking windows.

## What was on file and what is new

[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]]
controls counts at fixed denominator by logarithmic gap.
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_index|L15613]]
counts a specified range of growing distances. Here the count
includes all distances and denominators. A fixed threshold separates
the cases of bounded distance and bounded denominator from the
uniform state count.

The corpus search on 2026-12-26 covered the lemma ledger, theory,
research and library. Search terms included sparse edits, cycle
multiplicities, denominator cost, divisor ratios and signed sums.
This comparison makes no claim of priority outside the corpus.

## Standing

Author-recorded at tier 0. The Astra author adapted the working
paper. A separate Astra reader checked the argument there and
pointed out how to remove the density exception at large exponents.
The author checked that deduction against the two cited estimates.
The reader did not examine this final text. No verification record
is filed.

**Dependency roles.**
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]]
excludes growing sparse distance below the threshold.
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|L15601]]
bounds the count whenever both distance and the ratio of length to
distance exceed fixed thresholds.
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_index|L15613]]
supplies the irrational lower construction and the local test for
edits.
[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_index|L15620]]
bounds fixed distances and gives rationality of their limits.
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] gives
the two-sided cutoff in part (a).
[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]]
counts both signs at that cutoff by its explicit entropy estimate
(5).

The sparse argument uses
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the rational Subspace Theorem with finite places]]
in dimension at least two,
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin’s Theorem 3.2 outside the fixed places]]
and
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|the unit equation theorem of Evertse, Schlickewei, and Schmidt]]
(Theorem 1.1) with the hypotheses specified in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
The library records their statements. Their proofs are taken as
inputs. For the divisor pairs use
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_6_10|Dusart’s Theorem 6.10 on prime reciprocals]]
and
[[../library/ford_green_koukoulopoulos_2023_equal_sums_in_random_sets/lemma_2_2|Lemma 2.2 of Ford, Green, and Koukoulopoulos]]
in the ranges given in
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]].
The estimates are inputs. This use does not verify their proofs. The
last two cycle inputs above, with the hypotheses and finite
computations cited there, enter only the extension to every length
at upper exponents at least four. The integer lower construction is
elementary.

## How to verify

Read
[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/_proof|the proof]].
Check the order of the two thresholds, the exponent in the entropy
estimate and the exact distance of the modified prefix. See the
[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/evidence/_index|finite checks]]
for the command and coverage.

## Roadmap

The remaining question for integer targets two through four is
whether bounded denominators can be controlled at every length.
