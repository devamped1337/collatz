---
name: theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count
desc: |
  With N_K the number of nontrivial cycles with K odd elements and
  eta(K) = ceil(K log2 3) - K log2 3, the margin sum of L13628 gives
  N_K < 0.99254/eta(K), so N_K <= 1 when eta(K) >= 0.49627. With
  L13505 it gives fewer than 0.688 2^53 X^(25/6) cycles with K <= X,
  and fewer than 8169 X when X <= 2^8192. The individual exclusions
  follow already from the margin sum.
tags: []
sources: []
id: L14641
statement: |
  Use the shortcut map T(x) = x/2 for even x and T(x) = (3x + 1)/2 for
  odd x on the positive integers, and put theta = log_2 3. For K >= 1
  let N_K be the number of cycles of T other than {1, 2} with K odd
  elements, and eta(K) = ceil(K theta) - K theta. Then
  (a) N_K < 0.99254 / eta(K) for every K, so N_K <= 1 whenever
  eta(K) >= 0.49627;
  (b) for every real X >= 1, the number of cycles of T other than {1, 2}
  with at most X odd elements is below 0.688 * 2^53 * X^(25/6); it is
  below 8169 X when X <= 2^8192, and below 57 X when X <= 2^48.
  Clause (b) uses L13505 (b) and its proof, which rest on Dusart's
  published bound vartheta(x) - x < x/36260 for the sum vartheta(x) of
  ln p over the primes p <= x and on Khinchin's Theorems 13 and 19 on continued
  fractions, each used as stated.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13505
  - L13628
created: 2026-12-24T10:01:13Z
updated: 2026-12-26T08:37:50Z
---

# theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/_proof|_proof]]: Every cycle has length ceil(K log2 3), so its margin is eta(K) and the
margin sum of L13628 groups into the sum of N_K eta(K). Lower bounds on
eta(K) from L13505 then bound the plain count.

[[theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/evidence/_index|evidence/]]: Exact checks of the constants 0.688, 8169, 57 and 0.49627, and a test
of the chain from the margin bounds to the counts on every odd count up
to 20000.

***

**The margin sum of L13628, grouped by odd count, bounds the number of
cycles at each odd count; with L13505 it gives fewer than
0.688 2^53 X^(25/6) cycles with at most X odd elements.**

## Statement

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, and put
$\theta=\log_2 3$. For $K\ge1$ let $N_K$ be the number of cycles of $T$
other than $\{1,2\}$ with $K$ odd elements, and
$\eta(K)=\lceil K\theta\rceil-K\theta$. Then

- (a) $N_K<0.99254/\eta(K)$, so $N_K\le1$ when $\eta(K)\ge0.49627$;
- (b) for every real $X\ge1$, fewer than $0.688\cdot2^{53}X^{25/6}$
  cycles other than $\{1,2\}$ have at most $X$ odd elements; fewer than
  $8169X$ do when $X\le2^{8192}$, and fewer than $57X$ when
  $X\le2^{48}$.

Clause (b) uses
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]]
and the corollary in its proof, which rest on Dusart's published bound
for the sum of $\ln p$ over the primes and on Khinchin's Theorems 13
and 19 on continued fractions.

## What it says

Every cycle has length $\lceil K\theta\rceil$ by
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]],
so its margin depends only on $K$, and the margin sum of L13628 (1a)
equals $\sum_K N_K\,\eta(K)$. The weight $\eta(K)$ is the distance from
$K\theta$ up to the next integer, and the lower bounds on that distance
in L13505 turn the weighted count into a plain count: polynomial in $X$
at every size, and linear in $X$ for $X\le2^{8192}$. An odd count whose
margin is at least about one half carries at most one cycle.

## What it does not give

Clause (a) excludes every $K$ with $\eta(K)\ge0.99254$, directly
from the margin sum of L13628. Clause (b) bounds the number of
cycles. It allows one cycle at each odd count with a small margin.
The grouped margin sum
itself, its bound under the hypothesis that every start below $2^{68}$
reaches 1, the floor $K\ge12276$ and the resulting exclusion of odd
counts with $\eta(K)\ge0.15091$ under that hypothesis are those of
L13628 (1a) and (1b) and are not restated here;
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
has the larger floor $K\ge10781274$, from a check of every start below
$2^{40}$. The constants of (b) are those of L13505; nothing here
improves them.

## What was on file and what is new

L13628 (1a) and (1b) bound the sum of the margins over all cycles.
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]]
bounds the number $F(V)$ of cycle elements up to $V$ by
$10V^{19/20}$, and L13628 (2a) by $C_1V^{9273/10000}$ with a constant
that is not effective. A research page on the growth ceiling,
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|the equivalent forms of the growth ceiling]],
notes that a uniform margin $c$ would leave at most $50/(c\ln2)$
cycles.
[[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751 (d) counts the cycles with odd count at least M and below 2M]]
as $O(M^{25\nu/6})$, where $\nu<0.9273$ is the exponent of L13583 and
$25\nu/6=3.8636...$, with a constant that is not effective; summed over
dyadic ranges, this bounds the number of cycles with at most $X$ odd
elements by $O(X^{25\nu/6})$, an exponent below the $25/6$ of clause
(b).
[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]]
counts cycles restricted by spread or alphabet, not all cycles.

A bound at one odd count is on file.
[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573 (b)]]
and
[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|L15011 (c)]]
bound the number $H$ of closing words with $K$ letters 1 and length $A$.
A cycle with $K$ odd elements gives $A=\lceil K\theta\rceil$ of these
words, so L15011 gives $N_K\le\lceil Q/2\rceil$ with $Q$ at most
$1/(2^{A/K}-3)<K/(3\ln2\,\eta(K))$, and $N_K=0$ when every start up to
$Q$ reaches 1. Without a verified range that bound is of the order
$K/\eta(K)$, and (a) is smaller by a factor of the order $K$. With a
verified range it excludes every cycle at the odd counts where $Q$ lies
in that range, which (a) does not.

[[theory/g0_cycles/L13497_odd_step_count_sparsity/_index|L13497]]
under the hypothesis that every start below $2^{68}$ reaches 1, the
[[research/consequences_of_joined_claims|section on odd-step counts of a page of consequences]]
without that hypothesis, and
[[theory/g0_cycles/L15015_periods_in_short_intervals/_index|L15015]]
bound how many distinct odd counts, or distinct pairs of odd count and
period, lie in an interval of length $H$, by powers of $H$ below the
first. They do not count the cycles that share one odd count. Clause
(a) bounds those, and (b) counts every cycle, so neither (b) nor these
bounds contain the other.

What is new is narrow: the bound $0.99254/\eta(K)$ of (a), which has no
factor $K$; the explicit constants of (b); and the counts linear in $X$
for $X\le2^{8192}$ and $X\le2^{48}$, which in those ranges are of lower
order than the ineffective count of L13751 (d). Through $F(V)$ at the
bound $V=(2^{53}/3)X^{31/6}$ of L13505 (b), the count of L13496 gives
the exponent $(31/6)(19/20)=589/120$, and L13628 (2a) gives
$(31/6)(9273/10000)$ with an ineffective constant.

**The search behind "new".** Run on 2026-12-24 over the ledger, the
research pages, the theory pages and the library, by fixed strings:
`N_K`, `number of cycles`, `cycles with at most`, `sum of N_K`,
`0.49627`, `25nu/6`, `25 nu / 6`, `X^(25/6)`, `K^(-25/6)`, `cycle
pairs`, `closing words`, `odd-step counts` and `distinct odd counts`.
The library hits for `N_K`, `number of cycles` and `sum of N_K` concern
other objects. `25 nu / 6` and `cycle pairs` lead to L13751 (d), read
above; `K^(-25/6)` leads to L13505 and to the pages that cite it.
`closing words` leads to L13573 and L15011, and the last two strings to
L13497, L15015 and the page of consequences, all compared above. No
other row or page bounds the number of all cycles with a given odd
count, or with at most $X$ odd elements. No search of the literature
was run. This comparison makes no priority claim.

## Standing

Author-recorded, tier 0. No independent verification record is filed.
The statement and its argument come from a working text written in a
session of Claude Fable 5.2. A second reader, a separate fresh-context
session of Claude Opus charged to refute the text, found that it holds,
as a short corollary of L13628 and L13505, and checked its constants.
The card's author, a separate session of Claude Opus that took no part
in the working text or its check, derived the [proof](_proof.md) and
wrote the evidence program. A further separate fresh-context session of
Claude Opus rederived each step of the proof and ran its evidence
before the card was filed; that reading is not a review under the
verification rules and confers no tier. The sessions of Claude Opus ran
versions 5.5 and 5.6. Every reader is a language model in
its own context, and none is a human reader. The readers are a
different model from the writer of the working text; the card's author
and the readers are one model family, in separate contexts.

The proofs of L13628 and L13505, and the certificates behind them, were
not derived for this card; they are used as stated.

**Dependency roles.**
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a) gives the margin sum below 0.99254, the length ceil(K theta) of every cycle and K >= 12276]],
used in every clause. L13628 is tier 0; its clause 1 uses the tier 1
claim L13496.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b) and Corollary 6.2 of its proof bound eta(K) from below]],
used in (b). L13505 is tier 0 and rests
on
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's Proposition 5.1]],
used in its Lemma 4.1, and on
[[../library/khinchin_continued_fractions/theorem_13|Khinchin's Theorem 13]]
and
[[../library/khinchin_continued_fractions/theorem_19|Khinchin's Theorem 19]],
used in its Lemma 6.1 and so in Corollary 6.2. The library holds these
at read status *claims checked*.

## How to verify

Check that each cycle's margin equals $\eta(K)$, then the three lower
bounds on $\eta(K)$ and the arithmetic of the constants. The
[[theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/evidence/_index|exact checks]]
decide every constant and test the chain on all odd counts up to 20000.

## Roadmap

The clauses are complete as stated. The linear count comes from the
least margin among odd counts up to $X$, which is below $1/K$ at the
ladder rungs of
[[theory/g0_cycles/L46_records_are_rungs/_index|L46]].
With the same logarithm estimate from L13505, Corollary 6.2,
[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]] (d)
bounds the count including $\{1,2\}$ by $2^{20}X^h$ for
$1\le X\le2^{8192}$, with $h=H_2(\log_3 2)<1$ and $H_2$ the
binary entropy. A bound $o(X)$ for all large $X$, counting
multiplicities, remains open.
