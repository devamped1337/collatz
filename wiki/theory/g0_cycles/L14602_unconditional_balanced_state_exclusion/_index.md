---
name: theory/g0_cycles/L14602_unconditional_balanced_state_exclusion
desc: |
  The balanced source families of L2818, L2819 and L2820 contain no
  word of a positive 3x+1 cycle, with no logarithmic hypothesis: the
  gap bound of L14600 caps the cycle's minimum, and the complexity and
  spread bounds of L2824 then force too few distinct windows.
tags: []
sources: []
id: L14602
statement: |
  None of the balanced source words specified in L2818 for odd prime
  block counts r>=3, neither of the balanced coprime sources of L2819
  for r=2^j>=8, and none of the balanced sources of L2820 for odd prime
  r>=3 is the exponent word of a positive integer cycle of the odd map
  2^(e_i) x_(i+1)=3x_i+1. This is L2824 with its logarithmic
  hypothesis removed. The proof uses L14600, whose clause (b) uses
  Khinchin's Theorems 13 and 19 on continued fractions as published;
  L328 with L2640, which rest on Rhin's 1987 Proposition as published,
  give a second route. Arbitrary orders of the same blocks and
  arbitrary cycles are not covered.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L2824, L2818, L2819, L2820, L14600, L2640, L328]
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:25:52Z
---

# theory/g0_cycles/L14602_unconditional_balanced_state_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14602_unconditional_balanced_state_exclusion/_proof|_proof]]: Below K=4096 the finite check of L2824 applies. Above it, L14600
gives a minimum below 2^8 K^15 and the spread bound of L2824 a
maximum below 2^64 K^15, so windows of length 64+15b are all
distinct, more than the complexity bound of L2824 allows.

***

**Three infinite families of balanced block words contain no
$3x+1$ cycle word, at every length.**

## Statement

None of the balanced source words specified in
[[theory/g0_cycles/L2818_chain_free_state_descent/_index|L2818]] for
odd prime block counts $r\ge3$, neither of the balanced coprime
sources of
[[theory/g0_cycles/L2819_coprime_state_maximum_descent/_index|L2819]]
for $r=2^j\ge8$, and none of the balanced sources of
[[theory/g0_cycles/L2820_equal_clock_state_descent/_index|L2820]]
for odd prime $r\ge3$ is the exponent word of a positive integer
cycle of $2^{e_i}x_{i+1}=3x_i+1$. No logarithmic hypothesis is
assumed.

## What it says

[[theory/g0_cycles/L2824_balanced_state_exclusion/_index|L2824]]
proves this under an explicit lower bound for $A\ln2-K\ln3$. Its
tail argument bounds the minimum of a cycle by $2^8K^{15}$ through
that bound, and then the spread bound $\max/\min<2^{56}$ and integer
window separation show that a cycle word of length $K\ge4096$ would
need $K$ distinct windows of length $64+15\lceil\log_2K\rceil$, while
the family has at most $1110+\tfrac{225}2\lceil\log_2K\rceil$. Clause (c) of
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600]]
gives the bound on the minimum with no hypothesis, so the families
are excluded outright.

## What it does not give

It does not cover other orders of the same blocks, unbalanced block
lists, or arbitrary cycles. It says nothing about rational cycles at
other forcings, where scaling removes the integer spacing.

## What was on file and what is new

L2824 holds the exclusion under its hypothesis, and its finite check
of the 91 words with $K<4096$ needs no hypothesis.
[[theory/g0_cycles/L2640_integer_gap_source_bound/_index|L2640]]
states $m<180K^{14.3}$ for the minimum $m$ of a primitive nontrivial
cycle, through L328, which already gives the bound the tail of L2824
needs. Every word of the three families contains three consecutive
exponents $1$, a segment of multiplier $27/8>3$, so neither the paper's
lemma `lem_rising_cycles`, which excludes cycle words with no such
segment, nor
[[theory/g0_cycles/L15019_mixed_christoffel_words/_index|L15019]],
whose words below $\log_32$ have none, reaches them. New here: the
exclusion with no hypothesis, and the route through L14600, which uses
no bound of Rhin.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library's cards and the paper's parts were
searched for `L2824`, `L2818`, `L2819`, `L2820` and `balanced source`.
Besides its own card, L2824 is cited by five research pages of the
whole-source, source-coupling and state-rewrite sketches, which keep
its hypothesis; three of them link this card for the exclusion
without it. The rows of L2818, L2819 and L2820 assert no exclusion
of ordinary words. No claim states the exclusion without the
hypothesis, and none cites L2824 together with L2640, L328 or L14600.
No search of the literature outside the repository was made.

## Standing

Proved, tier 0, author-recorded by Plasma AI. No verification record
under the verification rules is filed.

- **Where the statement came from.** The join of L2824 with L328 and
  L2640 comes from a working text written by Claude Opus 5.5 or 5.6, which matched the hypotheses of
  conditional cycle claims with claims on file.
- **Who read it.** A second reader, a separate fresh-context session of
  Claude Opus 5.5 or 5.6 charged to
  refute the text, checked the join, through the bound
  $x_{\min}<K/(3\Lambda)$, and found that it holds.
- **Derived here.** The card's author, a separate session of Claude Opus 5.5 or 5.6 that took no part in
  the working text or its check, derived the proof on this page,
  including the route through L14600, which the second reader did not
  check.
- **Read before filing.** A further separate fresh-context session of
  Claude Opus 5.5 or 5.6 rederived
  each step of the proof before the card was filed. That reading is not
  a review under the verification rules and confers no tier.
- **Independence.** Every reader named here is a language model in its
  own context, and none is a human reader. The writer of the working
  text, its second reader, the card's author and the reader before
  filing are one model family, Claude Opus, in separate contexts. No
  step of the card was read once without being derived.

**Dependency roles.**
[[theory/g0_cycles/L2824_balanced_state_exclusion/_index|L2824 (tier 0)]]
supplies, in its statement, the complexity bound
$p_w(n)\le\tfrac{15}2n+630$, the spread bound $\max/\min<2^{56}$ and
the finite exclusion below $K=4096$; window separation is restated in
the proof.
L2818, L2819 and L2820 (tier 0) specify the families and state that
their words are primitive.
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600 (tier 0)]]
supplies $\Lambda>2^{-9}K^{-14}$; it rests on L2920 and L2921 (tier 0)
and on Khinchin's Theorems 13 and 19, held in the library at read
status claims checked.
[[theory/g0_cycles/L2640_integer_gap_source_bound/_index|L2640 (tier 0)]]
and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
give the second route, $m<180K^{14.3}$, from Rhin's 1987 Proposition
as published.

## How to verify

Read the [proof](_proof.md). It adds only comparisons of explicit
integers to the statements it cites, and it has no evidence program
of its own; the finite part is the shared evidence of L2824.

## Roadmap

Nothing is open for the stated families. Other orders of the same
blocks remain open in the
[[research/g0_cycles/nonaffine_words/source_constraints/_index|whole-source sketch]].
