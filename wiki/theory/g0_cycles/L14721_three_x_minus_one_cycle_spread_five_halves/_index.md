---
name: theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves
desc: |
  Every cycle of the map 3x - 1 other than {1} and {5, 7, 10} has an
  odd element above five halves of its least element, at every length;
  equivalently for the negative cycles of 3x + 1. The proof of L13505
  is carried to the other sign, with the floors of L14702 in the place
  of its empty tree. It excludes no cycle whose odd elements spread
  further, such as the cycle through 17, and bounds no cycle's size.
tags: []
sources: []
id: L14721
statement: |
  U(x) = x/2 for even x and (3x - 1)/2 for odd x on the positive
  integers. A cycle is a finite set of positive integers that U
  permutes cyclically.
  (a) Let z be the least element of a cycle other than {1} and
  {5, 7, 10}. Then the cycle has an odd element greater than 5z/2.
  The two excluded cycles have no such element: their largest odd
  elements are 1 and 7. The cycle through 17 has the odd element 91.
  (b) Equivalently, let T(x) = x/2 for even x and (3x + 1)/2 for odd x
  on the negative integers. A cycle of T there other than {-1} and
  {-5, -7, -10}, with greatest element -z, has an odd element less
  than -5z/2.
  The proof uses clauses (a), (b) and (c) of L14702 as stated, and
  Lemmas 11.1 and 11.2 of the proof of L13505. Through L14702 it rests
  on L14701, L14700 and Corollary 6.2 of the proof of L13505, on the
  published bound of Schoenfeld and Dusart on primes and Khinchin's
  Theorems 13 and 19, as stated, and on the finite computations of
  those claims. The one step that uses L14702 (b) and (c) has a second
  proof by an exact finite computation, a tree of least elements below
  2^53.
  [map: shortcut 3x-1]
status: proved
tier: 0
depends_on: [L13505, L14702]
created: 2026-12-26T12:08:14Z
updated: 2026-12-27T03:20:49Z
---

# theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_proof|_proof]]: Proof that a cycle of 3x - 1 other than {1} and {5, 7, 10} has an odd
point above five halves of its least element: the cycle identities,
the rotation of the ranks with the step 3y - t, a first count, the
range of at most 2^8192 odd points from the floors of L14702 and
again from a finite tree, convexity, the pair-sum lemmas of L13505, a
second count, the negative cycles of 3x + 1, and what the proof does
not give.

[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/evidence/_index|evidence/]]: Exact checks for the spread of the cycles of 3x - 1: the three known
cycles and the conjugacy with 3x + 1 on negative integers, the rank
lemmas on {5, 7, 10}, on model data and on rational cycles, every
integer comparison of the proof, the tree of least elements below
2^53, in which only the path of 5 survives, and controls.

***

**A cycle of `3x - 1` other than `{1}` and `{5, 7, 10}` has an odd
element above five halves of its least element.**

## Statement

On the positive integers let `U(x) = x/2` for even x and
`U(x) = (3x - 1)/2` for odd x. A **cycle** is a finite set of positive
integers that U permutes cyclically.

- **(a), the spread.** Let z be the least element of a cycle other than
  `{1}` and `{5, 7, 10}`. Then the cycle has an odd element greater
  than `5z/2`.
- **(b), negative cycles of `3x + 1`.** Let `T(x) = x/2` for even x and
  `T(x) = (3x + 1)/2` for odd x on the negative integers. A cycle of T
  there other than `{-1}` and `{-5, -7, -10}`, with greatest element
  `-z`, has an odd element less than `-5z/2`.

**The exceptions, exactly.** Three cycles of U are known: `{1}`,
`{5, 7, 10}` and a cycle of eleven elements with least element 17.
The first two are the only exceptions, and they fail the conclusion:
their largest odd elements are 1 and 7, below `5/2` and `25/2`. The
third satisfies it: its odd elements are 17, 25, 37, 55, 41, 61 and
91, and `91 > 85/2`. The claim holds at every cycle length and is
explicit.

**Inputs, by kind.** The proof uses three clauses of the statement of
[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702]]:
the ceilings (a) for the least element, the floor (b), `z > 2^30`, and
the floor (c), `K >= 31867`, for the number K of odd elements. It also
uses two lemmas from inside the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]],
Lemmas 11.1 and 11.2, which are not part of the statement of L13505.
Everything else about cycles of U is proved on the
[proof page](_proof.md). Standing names what these inputs rest on.

## What it says

Clause (a) is about the shape of a cycle of U that is not one of the
three known ones, if there is one: its odd elements cannot all lie
within a factor `5/2` of its least element. It is the statement of
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (a)]]
for the other sign of the map. For `3x + 1` the statement has one
exception, the trivial cycle; here it has two, and the second is not
trivial: in `{5, 7, 10}` the odd elements 5 and 7 are within a factor
`7/5`.

The proof follows sections 7 to 12 of the proof of L13505. Suppose the
odd elements lie in `[z, 5z/2]`. Doubling those below `2z` puts them
in one octave, and in order of size the map rotates their ranks. Two
counts follow from the fact that an endpoint is an integer fixed
modulo a power of 3 in an interval shorter than that power. The first
count, with the ceilings of L14702 (a), leaves no cycle with at most
`2^8192` odd elements and puts the least element above `K^4`. Above
`K^4` the doubled elements form a strictly convex list, which has few
equal pair sums, while paths with a binary choice at each of b
positions have many. That gives the second count, which contradicts
the ceiling `3z - 1 < 2^53 K^(31/6)` above `2^8192`.

The sign enters at three places.

- The rotation has the step `3y - t` in the place of `3y + t`. The
  two kinds of images share the endpoint `3z - 1`, and their order
  follows from their being distinct.
- The margin `K ln 3 - n ln 2` is positive and below `K/(3z - 1)`,
  where `3x + 1` has `K/(3z)`. The constants of the first count are
  derived again.
- The cycle `{5, 7, 10}` satisfies the hypotheses of the rank lemmas.
  So the range of at most `2^8192` odd elements cannot be closed by an
  empty tree, as it is for `3x + 1`. It is closed by the floors of
  L14702: the first count gives `K < 2^(71/5)`, which is below 18821,
  against `K >= 31867`. A second proof of that step uses a tree
  instead: among the odd `z' < 2^53`, only 5 has a path that stays in
  `[z', 5z'/2]` for 42 odd steps.

## What it does not give

- **No exclusion of a fourth cycle.** The claim excludes only cycles
  whose odd elements all lie within a factor `5/2` of the least
  element. It does not decide whether U has a cycle other than the
  three known ones.
- **No wider band.** The second count meets the ceiling of L14702 (a)
  only for a factor below about 2.5056, as for `3x + 1`. The floors of
  L14702 do not help there, because that comparison is made above
  `2^8192` odd elements. No better constant is claimed for cycles
  other than the known ones.
- **No bound on the number of odd elements, and none on the largest
  element.** In the cycle through 17 the ratio is `91/17`, and nothing
  here bounds such a ratio from above.
- **Not free of imports.** Through L14702 the proof rests on two
  published results and on finite computations of three other claims.
- **One map only.** Nothing is claimed for `3x + c` with another odd
  c, or for rational cycles. A rational cycle of 12 odd points with
  denominator 7153 lies in `[z, 5z/2]`; the
  [proof page](_proof.md) has it as a control.
  [[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_index|L14722]]
  (tier 0) treats every odd c prime to 3 and lists the cycles of
  spread at most `5/2` for `|c| <= 2000`.

## What was on file and what is new

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
(a) is the statement for `3x + 1`. The last section of its proof
notes that for `3x - 1` the odd points 5 and 7 form a cycle of spread
`7/5`, that the margin is negative there and that its Lemma 2.1 (iii)
fails; it does not say what holds for `3x - 1`.
[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702]]
gives the ceilings and the floors for cycles of U that the proof here
uses, and
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]] and
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]]
the two-sided bound behind them. Several claims about `3x + 1` keep
the cycles of `3x - 1` as controls that their arguments must not
exclude: the proof of
[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|L2439]],
which has the spread `12/5` for `3x + 1`, records the ratio `7/5` of
the cycle through 5; the proof of
[[theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|L2636]]
records its word; the card of
[[theory/g0_cycles/L2170_narrow_integer_cycle_bound/_index|L2170]]
names the cycles through 5 and 17; and the card of
[[theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/_index|L14642]]
notes that its clause (a) fails for both. For `3x + 1` larger factors
are on file in ranges of K:
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714]]
(c1) states the spread above 3.83525 for `2 <= K <= 2^16777216`,
[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713]]
(a1) states it above 2.8464 for every sufficiently large K, with a
threshold that is not effective, and
[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]]
counts the cycles of bounded spread. These three concern positive
rational cycles of `3x + 1`. None of the claims named here states a
spread bound for `3x - 1`.

New here are the statement for `3x - 1` with its exact exceptions, the
proof at the other sign with its constants, and the tree of least
elements for `3x - 1`.

**The search behind "new".** A search on 2026-12-26 of the ledger, the
theory and research pages, the library's cards and the paper's parts
for the map under its names (`3x - 1`, `3n - 1`, negative cycles of
`3x + 1`) together with spread, the greatest or largest odd element,
five halves, `5z/2`, `5/2` and `12/5`, and for the proof's own terms
(rotation of the ranks, tree of least elements, confined paths) found
the pages named above, the paragraph on the sign test in
`wiki/research/frontiers.md`, and no spread statement for `3x - 1` or
for negative cycles of `3x + 1` and no tree of least elements for
`3x - 1`. No search of the literature outside the repository was
made, so nothing is asserted about what is in print.

## Standing

Proved, tier 0. The result is author-recorded and no independent
verification record is filed. Claude Fable wrote the argument. An
earlier outline of it was read by a second pass of Claude Fable, and
the corrections of that pass are incorporated. A third pass of Claude
Fable read the proof page line by line, recomputed its constants and
compared the cited clauses of L14702 and the two cited lemmas with
their pages, and found no gap. Neither reading is a review under the
verification rules and neither confers a tier. All three are passes of
one model. No Lean declaration covers the claim.

**Dependency roles.**

- *Used through its statement.* The tier 0
  [[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702]].
  Its clause (a) gives `3z - 1 < 2^53 K^(31/6)`, and the forms
  `3z - 1 < 8230 K^2/ln 2` for `K <= 2^8192` and
  `3z - 1 < 57 K^2/ln 2` for `K <= 2^48`; it enters sections 5, 6, 8
  and 9 of the proof. Its clauses (b) and (c) give `z > 2^30` and
  `K >= 31867` for a cycle other than the three known ones; they
  enter only the first proof of Proposition 5.1.
- *Used through two lemmas of its proof.* The tier 0
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]].
  Lemma 11.1 of its proof bounds the equal pair sums of a list with
  increasing gaps, and Lemma 11.2 bounds from below the chance that
  two pairs of random binary vectors have equal sums. They are proved
  inside that proof, they mention no map, and they are not part of the
  statement of L13505. Clause (a) of L13505 itself is not used.
- *Reached through L14702.* The tier 0
  [[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]]
  and
  [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]], and
  Corollary 6.2 of the proof of L13505. With them come the published
  results that those claims use as stated:
  [[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's Proposition 5.1, a bound for the sum of ln p over the primes up to x]],
  of which the weaker constant 1.000081 of Schoenfeld suffices,
  [[../library/khinchin_continued_fractions/theorem_13|Khinchin's Theorem 13]]
  and
  [[../library/khinchin_continued_fractions/theorem_19|Khinchin's Theorem 19, Legendre's criterion]].
  With them come also their finite computations: for the bound of
  L14700 and for Corollary 6.2, the certificates of L13505 on least
  common multiples, on its integrand and on the partial quotients of
  `log2 3` up to the first denominator above `2^8192`; for L14702 (b)
  and (c), the scan of the odd starts below `2^30` and the search
  among the convergents with denominator below 33413.
- *Not used by the first proof.* One finite computation of this
  claim, the tree of least elements, belongs to the second proof of
  Proposition 5.1. That proof uses L14702 (a) and not (b) or (c). So
  the claim stands on L14702 (a), the two lemmas of L13505 and either
  the two floors of L14702 or the tree.

## How to verify

Read the [proof page](_proof.md) beside sections 7 to 12 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]];
each lemma names its counterpart and says what differs. Check first
the order of the images at `3z - 1` in Lemma 3.1, the constants of
Lemma 4.3, and the two steps of the first proof of Proposition 5.1,
where the margin is smallest: the comparison fails from
`K = 2^(71/5)` on, and the floor is 31867. Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/evidence/main.py

The run takes a few seconds. It checks the known cycles, the rank
lemmas on `{5, 7, 10}` and on rational cycles, every integer
comparison of the proof and the tree. The
[evidence page](evidence/_index.md) says what the checks can and
cannot show.

## Roadmap

No mathematical gap is known in the proof as written. The claim
stands at tier 0 until an independent review of this text is filed,
and it inherits the tier 0 standing of L14702, L14701, L14700 and
L13505 and their imports.

Two questions are left. Whether U has a cycle other than the three
known ones. And whether the factor `5/2` can be raised for such a
cycle: the method stops near 2.5056 at either sign, and the cycle
through 17 shows only that no factor from `91/17` on can hold for
every cycle other than the two excluded ones. The carry-over to
`3x + c` with another odd c prime to 3 is
[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_index|L14722]]
(tier 0): each such map has finitely many cycles of spread at most
`5/2`, with an explicit bound, and for `|c| <= 2000` they are listed.
Whether the larger factors that L13713 and L13714 state for `3x + 1`
carry to U is not examined.
