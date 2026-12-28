---
name: theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost
desc: |
  Counting possible states bounds the number of rational cycles at a
  fixed cost. The estimate uses a dyadic range below the square root
  scale and a uniform bound when both the distance and its
  complementary length scale are large.
tags: []
sources: []
id: L15601
statement: |
  For shortcut T on rationals of odd denominator, count cycles of
  either sign up to rotation, of least period n. The branches for even
  and odd reduced numerator are x/2 and (3x+1)/2. Fix a mixed binary
  word B with primitive root U of length l and fraction h of ones. Let
  b be the reduced positive denominator, d the minimum number of
  single-letter insertions, deletions and substitutions from a
  rotation of the departure word to B^j for j>=0. Use natural logs,
  beta=max(ln 2,h ln 3), C=d ln(b)/n. For fixed A>=4 beta put
  J=1+floor((sqrt(A/beta)-1)^2). For D tending to infinity with
  D=O(sqrt(n)), the count with C<=A and D<=d<=2D is at most
  n^(-1+o(1))(n/D)^J. For any fixed A there is R such that the count
  with C<=A, d>=R and n/d>=R is at most n^(J-1+o(1)) for A>=4 beta and
  zero for A<4 beta. Along sparse sequences d tending to infinity with
  d=o(n), C<=A<9 beta implies d=O(sqrt(n)). Assume the finite-place
  rational Subspace Theorem in dimension at least two, Levin Theorem
  3.2 outside S and Evertse-Schlickewei-Schmidt Theorem 1.1 as in
  L15512.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15512, L15600]
created: 2026-12-26T19:34:30Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_proof|_proof]]: Count cosets and phases in the reduced series, restrict the periods
when balance is available, then divide by the number of regular
states per primitive word.

[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/evidence/_index|evidence/]]: Enumerate primitive words, returning points and rotation classes
through length twelve.

***

**Counting possible states bounds the number of rational cycles at a
fixed cost.**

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

Fix $A\ge4\beta$ and set $J=1+\lfloor(\sqrt{A/\beta}-1)^2\rfloor$.
If $D\to\infty$ and $D=O(\sqrt n)$, the number of cycles with
$C\le A$ and $D\le d\le2D$ is at most
$$
 n^{-1+o(1)}(n/D)^J.
$$
For each fixed $A$ there is a threshold $R$ such that the count with
$C\le A$, $d\ge R$ and $n/d\ge R$ is at most $n^{J-1+o(1)}$ for
$A\ge4\beta$ and is zero for $A<4\beta$. No restriction on the
fraction of ones is needed. Along any sequence with $d\to\infty$,
$d=o(n)$ and $C\le A<9\beta$, one has $d=O(\sqrt n)$.

## What it says

For $8\beta\le A<9\beta$ the uniform bound is $n^{3+o(1)}$. At each
period a cycle supplies order $n$ distinct regular states. Keeping
that factor is necessary for the exponent three.

## What it does not give

The dyadic estimate requires its stated upper bound on distance. The
proof gives no effective size for the threshold.

## What was on file and what is new

[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]]
charges one progression per pole group. Counting every contributing
coset instead and using the congruence for the state bounds
multiplicity at a given length.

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
forces the prescribed fraction at small distance and supplies the
directional decomposition.
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]]
gives the regular origins, the logarithmic degree formula and
separate charges for pole groups.

The sparse argument uses
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the rational Subspace Theorem with finite places]]
in dimension at least two,
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin’s Theorem 3.2 outside the fixed places]]
and
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|the unit equation theorem of Evertse, Schlickewei, and Schmidt]]
(Theorem 1.1) with the hypotheses specified in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
The library records their statements. Their proofs are taken as
inputs.

## How to verify

Read
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_proof|the proof]].
Check which step needs the exact weight. For larger distances the
congruence alone bounds the number of choices of directions. See the
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/evidence/_index|finite checks]]
for the command and coverage.

## Roadmap

The constructions in
[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/_index|L15612]]
and
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_index|L15613]]
test sharpness in different cost intervals.
