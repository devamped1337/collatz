---
name: theory/g0_cycles/L14604_unconditional_three_run_core_exclusion
desc: |
  A positive 3x+1 cycle whose exponent period tiles into exponents at
  least two, seven-exponent words of total twelve and single ones,
  with the leftover ones in at most three circular runs, is the
  cycle 1,2. The minimum premise of L2982 comes from L2921.
tags: []
sources: []
id: L14604
statement: |
  Let a positive ordinary 3x+1 cycle have K odd steps. Suppose one
  cyclic period of its positive odd exponents can be tiled by single
  exponents e>=2, seven-exponent words of total twelve, and single
  exponents one. If the unabsorbed single ones form at most three
  circular runs, then the shortcut cycle is 1,2. This is L2982 with
  its premise m<(2^18433/3)K^(17/3) on the minimum m removed; L2921
  supplies it. No published theorem is used beyond those the cited
  claims use.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L2982, L2921]
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:25:52Z
---

# theory/g0_cycles/L14604_unconditional_three_run_core_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14604_unconditional_three_run_core_exclusion/_proof|_proof]]: A nontrivial cycle of the stated shape has its minimum below
(2^18433/3)K_0^(17/3) by L2921, with K_0 its primitive period, and
so below the premise of L2982 at K, which then makes it trivial.

***

**A positive $3x+1$ cycle built from contracting cores with at most
three leftover runs of ones is the trivial cycle, at every length.**

## Statement

Let a positive ordinary $3x+1$ cycle have $K$ odd steps. Suppose one
cyclic period of its positive odd exponents can be tiled by single
exponents $e\ge2$, seven-exponent words of total twelve, and single
exponents one. If the unabsorbed single ones form at most three
circular runs, then the shortcut cycle is $1,2$.

Conventions are those of L2982: unit shortcut rows are $x/2$ at even
labels and $(3x+1)/2$ at odd labels, the odd exponents record the
complete divisions between consecutive odd labels, and ordinary means
that every label is an integer.

## What it says

[[theory/g0_cycles/L2982_three_run_contracting_core_exclusion/_index|L2982]]
proves this for cycles whose minimum $m$ satisfies
$m<(2^{18433}/3)K^{17/3}$. The second assertion of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
gives that bound for every nontrivial positive cycle, so a nontrivial
cycle of the stated shape would meet the premise and be excluded.
There is no bound on the number of core tokens or on their sizes.

## What it does not give

Cycles with four or more leftover runs of ones, or with cores outside
the two token kinds, are not covered.

## What was on file and what is new

L2982 holds the exclusion under its minimum premise, and its card
names L2921 as the motivation for that premise without joining them.
The paper's lemma `lem_rising_cycles` says that the shortcut parity
word of every positive integer cycle other than $1,2$ has a segment of
multiplier above three. It therefore excludes the cycles of the stated
shape whose word has no such segment, but not those whose leftover runs
or cores contain three consecutive ones, which the shape allows.
New here: the exclusion with no premise.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library's cards and the paper's parts were
searched for `L2982` and `18433`, and the ledger for `circular runs`,
`contracting core` and `seven-exponent`. L2982 is cited by three
research pages of the contextual-height and residue-circuit sketches,
each of which links this card for the exclusion without the premise,
and by L2995. The proof page of L2995 names L2921 for its own copy of
the minimum premise, which it keeps as a hypothesis together with
others. No other ledger row describes this tiling, and no claim states
the exclusion without the premise. No search of the literature outside
the repository was made.

## Standing

Proved, tier 0, author-recorded by Plasma AI. No verification record
under the verification rules is filed.

- **Where the statement came from.** The join of L2982 with L2921 comes
  from a working text written by Claude Opus 5.5 or 5.6, which matched the hypotheses of conditional
  cycle claims with claims on file.
- **Who read it.** A second reader, a separate fresh-context session of
  Claude Opus 5.5 or 5.6 charged to
  refute the text, checked the join and found that it holds.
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
[[theory/g0_cycles/L2982_three_run_contracting_core_exclusion/_index|L2982 (tier 0)]]
supplies the exclusion under the premise.
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 (tier 0)]]
supplies the premise through its cycle consequence; it carries a Lean
declaration without a fidelity audit, and rests on L2919 and L2920.

## How to verify

Read the [proof](_proof.md). It adds one comparison to the statements
it cites and has no evidence program of its own.

## Roadmap

Nothing is open for the stated shape. Cycles with more leftover runs
remain open in the
[[research/g0_cycles/cyclic_lag_minors/contextual_heights/_index|contextual-height sketch]].
