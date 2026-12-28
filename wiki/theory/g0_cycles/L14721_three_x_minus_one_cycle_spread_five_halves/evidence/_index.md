---
name: theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/evidence
desc: |
  Exact checks for the spread of the cycles of 3x - 1: the three known
  cycles and the conjugacy with 3x + 1 on negative integers, the rank
  lemmas on {5, 7, 10}, on model data and on rational cycles, every
  integer comparison of the proof, the tree of least elements below
  2^53, in which only the path of 5 survives, and controls.
tags: []
sources: []
created: 2026-12-26T12:08:14Z
updated: 2026-12-26T12:08:14Z
---

# theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/evidence

[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/_index|..]]

[[theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/evidence/main.py

The full run takes a few seconds and makes 71 checks. `--quick` makes
the same 71 checks on reduced ranges and takes about a second: words of
at most 12 exponents in the place of 18, the tree below `2^45` in the
place of `2^53`, and the comparison with direct iteration below `2^14`
in the place of `2^20`. Both modes run the tree below `2^37`, the range
that the proof needs. Exit status 0 means every check passed. The
program uses the Python standard library and the repository checker,
reads no input and writes no file.

Integer and fraction arithmetic is exact. `ln 2` and `ln 3` enter only
through two rational bounds each, from the series of `2 atanh(1/3)` and
`2 atanh(1/5)` at 256 bits, and a comparison counts only when it holds
at the unfavourable bound.

**What the checks can and cannot show.** [The proof](../_proof.md)
marks one finite computation as **Certificate**, the tree of section
9; item 7 below reruns it, and the second proof of Proposition 5.1 is
wrong if it fails. The first proof of that proposition uses no
computation of this program: its finite inputs are those of L14702,
which this program does not rerun. The other items confirm identities
and constants. No cycle of `3x - 1` beyond the three known ones is
known, so the lemmas about such a cycle cannot be run on one. Item 2
runs sections 3 and 4 on `{5, 7, 10}`, which satisfies their
hypothesis; item 3 tests the combinatorial part of the cells on model
data; item 4 runs the identities on rational cycles; and item 8 has a
rational cycle on which the last step of the first count must fail.
The program checks neither Lemma 11.1 nor Lemma 11.2 of the proof of
L13505, which the proof cites; the evidence of L13505 tests them on
model data. A passing run does not replace the reading of the proof.

**What is checked.** Section and lemma numbers are those of the proof
page.

1. **Section 2.** Iterating the map from 1, 5 and 17 gives the cycles
   `{1}`, `{5, 7, 10}` and the cycle of eleven elements through 17,
   with `(n, K)` equal to `(1, 1)`, `(3, 2)` and `(11, 7)`. Their
   largest odd elements are 1, 7 and 91, so the conclusion of clause
   (a) fails on the first two and holds on the third. Each satisfies
   the step identity of Lemma 2.1 (ii), the word formula for its odd
   points, and `0 < K ln 3 - n ln 2 < K/(3z - 1)`. For
   `1 <= x <= 10^5`, `T(-x) = -U(x)`, and the negatives of the three
   cycles are cycles of T, as section 10 uses.
2. **Sections 3 and 4 on `{5, 7, 10}`.** The normalized points are 10
   and 14 with both tolls 2 and `s = 1`. Identity (3.1) holds, `3y - t`
   lies in `[6z - 2, 12z - 4]`, the image of rank 0 is `3z - 1`, and
   the images of the second kind lie above those of the first. The
   positions of Lemma 3.2 and the count of Lemma 3.3 hold with
   `M = 1`, and the endpoint identity of Lemma 4.1 holds at the clocks
   1 to 12. At `k_0 = 3` the floors and tolls determine the starting
   rank, and `K <= (k_0 + 1) 2^(k_0)`. The cycle through 17 has the odd
   point 91, at least `4z`, so section 3 does not apply to it.
3. **Section 4, the cells.** For four triples `(K, s, M)` and clocks k,
   the floors alone cut the ranks into at most `k + 1` classes, the
   cells are intervals, there are at most `3k + 1` of them, their
   ending ranks are consecutive, and their available positions add up
   to `k M`.
4. **Sections 3 and 4 on rational cycles.** Every primitive word of at
   most 18 exponents in `{1, 2}` with `3^K > 2^n` is taken up to
   rotation; 2056 of them give a rational cycle in `[z, 5z/2]`, and on
   393 of these the ranks advance by `n - K`. On those 393, identity
   (3.1), Lemma 3.2, Lemma 3.3 and the endpoint identity at the clocks
   of sections 4 and 8 hold exactly. In quick mode the numbers are 203
   and 85.
5. **Sections 4 and 5.** The comparisons behind `alpha > 19/12`,
   `rho < 13/64` and `6^rho < 3/2`; the largest value `40/3` of
   `(27/8) k (k + 1) (2/3)^k`, its decrease from `k = 5` and its value
   below `1/2` at `k = 20`; the three constants `2^17`, 13 and 7 of
   Lemma 4.3 (iii); the bound `256 k_0 < K` of step 0; the ceilings
   `2^12 K^2` and `28 K^2`; and the two comparisons of the first proof
   of Proposition 5.1, which fail at `h = 48` and at `h = 71/5` and
   from there on, with `2^(71/5) < 18821 < 31867`.
6. **Sections 6 and 8.** The comparison of Lemma 6.1 at `h = 8192`, the
   bounds on `ln 2` that Lemma 6.2 and Proposition 8.2 use, the bounds
   on sigma, and the last comparison of the proof at `h = 8192`.
7. **Section 9.** The two comparisons of the second proof fail at
   `h = 48` and at `h = 16` and from there on. *The certificate:* the
   tree of the odd `z'` with `3 <= z' < 2^53` whose path is confined
   has more than one member at every depth below 42 and exactly one,
   the number 5, at depth 42 and at every depth up to 96; its widest
   level has 2049 words, and 9415 words are kept through depth 42.
   Below `2^37` the numbers are 30, 129 and 935, and in quick mode,
   below `2^45`, they are 36, 513 and 3214. Below `2^20` the tree
   agrees with direct iteration of the map at every depth up to 64.
8. **Controls.** With `3x + 1` the same tree program gives the numbers
   of L13505: empty at depth 41, widest level 2048, 9651 words. The
   path of 5 is confined for 10000 steps. The comparison of step 2 of
   the first proof does not fail at `h = 14`, and with 13 in the place
   of 7 it would not fail at `K = 31867`. The bound `1/2` of Lemma 4.3
   (ii) fails at `k = 19`. Of the rational cycles of item 4, 1663 have
   ranks that do not rotate. The rational cycle with exponents 1, 1,
   2, 2, 1, 2, 2, 1, 1, 2, 2, 2 and denominator 7153 lies in
   `[z, 5z/2]`, its ranks rotate, its normalized list is strictly
   convex and the endpoint identity holds on it; at the clock 6 the
   starting ranks 10 and 11 lie in one cell, meet the same tolls and
   end at the ranks 4 and 5, whose normalized points differ by the
   number `3^6 * 292 / 7153`.
