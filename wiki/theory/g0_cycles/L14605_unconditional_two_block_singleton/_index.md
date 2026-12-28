---
name: theory/g0_cycles/L14605_unconditional_two_block_singleton
desc: |
  Every coprime two-block rotation presentation of the word of a
  nontrivial positive 3x+1 cycle has one block used once and long
  blocks, with no logarithmic hypothesis and without Dusart's bound:
  L12550 gives K >= 8192 and L14600 the gap bound L11672 assumes.
tags: []
sources: []
id: L14605
statement: |
  Let a nontrivial positive ordinary 3x+1 cycle have original
  primitive odd period K and total A. Present its exponent word with
  two nonempty positive blocks B_0,B_1 of lengths k_0,k_1 and coprime
  positive multiplicities n_0,n_1, in the rotation arrangement
  sigma(j)=0 if j*n_1 mod (n_0+n_1)<n_0 and sigma(j)=1 otherwise.
  Then h=k_0+k_1 satisfies
  h>K log_3 2-13.3 log_3 A-log_3(4/3), and min(n_0,n_1)=1.
  This is L11672 with its hypotheses K>=1636 and
  A ln 2-K ln 3>=A^(-13.3) removed; L12550 and L14600 supply them.
  The proof uses L14600, whose clause (b) uses Khinchin's Theorems 13
  and 19 on continued fractions as published, and no other published
  theorem beyond those that L11672 and L12550 use. The same conclusion follows from L13505(b), which also uses
  Dusart's published bound on theta(x), with L13628(1a), as the
  research page on statements that follow by joining claims derives;
  what this claim adds is the conclusion without Dusart's bound.
  Repeated presentations and the existence of a useful presentation
  are not asserted.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L11672, L12550, L14600, L13505]
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:25:52Z
---

# theory/g0_cycles/L14605_unconditional_two_block_singleton

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14605_unconditional_two_block_singleton/_proof|_proof]]: L12550 gives K >= 8192 >= 1636 for the primitive period, and clause
(c) of L14600 at (n,K)=(A,K) gives a gap above A^(-13.3). These are
the two hypotheses of L11672, which then gives the claim. L13505(b)
gives the gap bound by a second route.

***

**In every coprime two-block rotation presentation of a $3x+1$
cycle word, one block occurs once, at every length.**

## Statement

Let a nontrivial positive ordinary $3x+1$ cycle have original
primitive odd period $K$ and total $A$. Present its exponent word
with two nonempty positive blocks $B_0,B_1$ of lengths $k_0,k_1$ and
coprime positive multiplicities $n_0,n_1$, in the rotation
arrangement: the $j$-th block is $B_0$ when
$jn_1\bmod(n_0+n_1)<n_0$ and $B_1$ otherwise. Then $h=k_0+k_1$
satisfies

$$h>K\log_32-13.3\log_3A-\log_3(4/3),$$

and $\min(n_0,n_1)=1$. The proof uses no published theorem beyond
Khinchin's Theorems 13 and 19 on continued fractions, through L14600,
and those that L11672 and L12550 use; in particular it does not use
Dusart's bound on primes.

## What it says

[[theory/g0_cycles/L11672_christoffel_block_complexity/_index|L11672]]
proves this under two hypotheses: $K\ge1636$ and
$\Lambda=A\ln2-K\ln3\ge A^{-13.3}$. Its proof reads the second as
Rhin's Proposition.
[[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550]]
gives $K\ge8192$ for every primitive nontrivial cycle, and clause (c)
of
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600]]
gives $\Lambda>A^{-13.3}$ for every $K\ge4$, so both hypotheses always
hold. The two blocks of such a presentation together carry nearly
$K\log_32$ letters, so a cycle word cannot be a balanced
arrangement of two short blocks.

## What it does not give

It does not say that any useful two-block presentation exists, and
it says nothing about repeated presentations; the split of a word
into two blocks used once each always escapes it.

## What was on file and what is new

L11672 holds the bound and the singleton under its two hypotheses,
and its proof names a finite floor $K\ge1636$ in a research page.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
gives $\Lambda>2^{-53}K^{-25/6}$, which implies the logarithmic
hypothesis once $K\ge29$. The
[[research/consequences_of_joined_claims|page on statements that follow by joining claims]]
joins it with L11672 and with the floor $K\ge12276$ of L13628(1a),
and so already derives the bound and the singleton with no
hypothesis, through Dusart's published bound. When the shortcut
parity words of both blocks are upper Christoffel words of distinct
slopes below $\log_32$,
[[theory/g0_cycles/L15019_mixed_christoffel_words/_index|L15019]]
shows that no arrangement of them is a cycle word, so there the
conclusion holds vacuously; for general blocks L15019 says nothing.
New here: the same conclusion through L14600, with no use of Dusart's
bound.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library's cards and the paper's parts were
searched for `L11672`, and the ledger for `Christoffel`, `two-block`
and `multiplicit`. Besides its own card, L11672 is cited by two
research pages of the rotation-eliminant sketch, whose main page
links this card and neither of which names L12550, L13505 or L14600,
and by the page on
joined claims named above, which derives the conclusion through
L13505(b). The other ledger rows on Christoffel arrangements, L11671
and L11673, give a transfer identity and a different family. No claim
or page states the singleton without both the hypotheses and Dusart's
bound. No search of the literature outside the repository was
made.

## Standing

Proved, tier 0, author-recorded by Plasma AI. No verification record
under the verification rules is filed.

- **Where the statement came from.** The join comes from a working text
  written by Claude Opus 5.5 or 5.6, which removed the logarithmic hypotheses of L11672, L12662 and
  L11666 with the case split that L14600 states.
- **Who read it.** A second reader, a separate fresh-context session of
  Claude Opus 5.5 or 5.6 charged to
  refute the text, checked the join, by that route and by the route
  through L13505(b), and found that it holds.
- **Derived here.** The card's author, a separate session of Claude Opus 5.5 or 5.6 that took no part in
  the working text or its check, derived the proof on this page.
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
[[theory/g0_cycles/L11672_christoffel_block_complexity/_index|L11672 (tier 0)]]
supplies the conclusion under its two hypotheses; its input L11671
enters only through its statement.
[[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550 (tier 0)]]
supplies $K\ge8192$ by an exact finite computation.
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600 (tier 0)]]
supplies $\Lambda>A^{-13.3}$; it rests on L2920 and L2921 (tier 0) and
on Khinchin's Theorems 13 and 19, held in the library at read status
claims checked.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0)]]
gives the second route through its clause (b), which also rests on
Dusart's published bound.

## How to verify

Read the [proof](_proof.md). It adds a few comparisons to the
statements it cites and has no evidence program of its own; the
comparison behind the second route is checked by the evidence of
L14600.

## Roadmap

Nothing is open for the stated presentations. Whether a cycle word
has a two-block presentation with both blocks short remains part of
the
[[research/g0_cycles/nonaffine_words/rotation_eliminants/_index|rotation-eliminant sketch]].
