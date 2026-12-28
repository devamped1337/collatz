---
name: theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles
desc: |
  The single-loop antiperiod words of L11669, the three-block interval
  words of L11673 and the twisted antiperiod words of L11674 are never
  words of positive 3x+1 cycles, without Dusart's bound: L14600 gives
  their logarithmic hypothesis and L13628(1a) their floors. Interval
  words with no rising block are excluded by a lemma of the paper.
tags: []
sources: []
id: L14607
statement: |
  (a) No word UV of the single-loop family of L11669, for any
  u,v,w>=0, is the exponent word of a positive integer cycle of the
  odd map 2^(e_i) x_(i+1)=3x_i+1.
  (b) No word W of the three-block family of L11673, for any coprime
  s,p>0 and 0<c<s, is the exponent word of such a cycle.
  (c) No word UV of the twisted antiperiod family of L11674, with s
  loops (0,0,4) and p loops (0,0,8) for coprime s,p>0 in the order
  sigma(j)=0 iff j*p mod (s+p)<s for j=0,...,s+p-1, is the exponent
  word of such a cycle.
  These are the conditional exclusions of L11669, L11673 and L11674
  with their logarithmic hypothesis and their period and minimum
  floors discharged: L14600 gives A ln 2-K ln 3>A^(-13.3) whenever it
  is positive and K>=4, and L13628(1a) gives K>=12276 and minimum at least 2^24
  for every nontrivial cycle. The proof uses L14600, whose clause (b)
  uses Khinchin's Theorems 13 and 19 on continued fractions as
  published, and no other published theorem beyond those that L11668,
  L11669, L11673, L11674 and L13628(1a) use. The same three exclusions
  follow from L13505(b), which also uses Dusart's published bound on
  theta(x), as the research page on statements that follow by joining
  claims derives. The members of (b) with c<=3p, s-c<=3p and s<=5p are
  exactly those whose shortcut parity word has no segment of
  multiplier above three; lem_rising_cycles of the paper, which uses
  neither published bound, already excludes them. What this claim adds
  is (a), (c) and the members of (b) with c>3p, s-c>3p or s>5p,
  without Dusart's bound. Arbitrary loop lists, loop orders and
  interval families are not covered.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L11669, L11673, L11674, L11668, L14600, L13628, L13505]
created: 2026-12-24T10:07:46Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/_proof|_proof]]: A cycle word of any of the three families is the word of a nontrivial
cycle, so L13628(1a) gives K >= 12276 and minimum at least 2^24, and
clause (c) of L14600 gives the logarithmic bound at the counts each
card uses. The three conditional exclusions then apply.

[[theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/evidence/_index|evidence/]]: Checks the floor comparisons of the proof and tests the small members
of the three families directly: none is the word of a positive 3x+1
cycle.

***

**Three infinite families of structured exponent words contain no
$3x+1$ cycle word, at every length.**

## Statement

The families are those of the cited cards, with their notation;
$n^{[r]}$ is $r$ repetitions of $n$.

* **(a)** For $u,v,w\ge0$ let
  $P=(2^{[u+1]},5,1^{[v]},4,1^{[w+3]},2,1)$,
  $Q=(2^{[u]},3,1^{[v+2]},2,5,1^{[w]},3,1,1)$,
  $U=(1,1,3)P(2,1,3)$ and $V=(5,1,1)Q(1,1,2)$. No word $UV$ is the
  exponent word of a positive integer cycle of
  $2^{e_i}x_{i+1}=3x_i+1$.
* **(b)** For coprime $s,p>0$ and $0<c<s$, label $v_j=jp\bmod(s+p)$ by
  $B_0=(1,2)$ on $[0,c)$, $B_1=(2,1)$ on $[c,s)$ and $B_2=(2,3)$ on
  $[s,s+p)$, and let $W$ be their concatenation. No $W$ is the
  exponent word of such a cycle.
* **(c)** For coprime $s,p>0$, form the antiperiod word $UV$ of
  L11668 with $s$ loops $(u,v,w)=(0,0,4)$ and $p$ loops $(0,0,8)$,
  ordered by $\sigma(j)=0$ iff $jp\bmod(s+p)<s$ for $0\le j<s+p$.
  No such $UV$ is the exponent word of such a cycle.

The proof uses no published theorem beyond Khinchin's Theorems 13 and
19 on continued fractions, through L14600, and those that L11668,
L11669, L11673, L11674 and L13628(1a) use; in particular it does not use Dusart's bound on primes.
The members of (b) with $c\le3p$, $s-c\le3p$ and $s\le5p$ are already
excluded by a lemma of the paper on rising blocks, as described below.

## What it says

[[theory/g0_cycles/L11669_conditional_single_loop_exclusion/_index|L11669]],
[[theory/g0_cycles/L11673_complementary_interval_exclusion/_index|L11673]]
and
[[theory/g0_cycles/L11674_balanced_twisted_family_exclusion/_index|L11674]]
exclude these families from being cycle words under three kinds of
input: the bound $\Lambda\ge A^{-13.3}$ on the positive gap, a floor
on the primitive period, and, for (c), a floor on the minimum. Clause
(c) of
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600]]
gives the first for every count pair, and clause (1a) of
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
gives the floors $K\ge12276$ and minimum at least $2^{24}$, larger
than the floors $1636$ and $330750$ that the cards use. Each family is
therefore excluded outright.

## What it does not give

It covers only the three families as specified: one loop in (a),
three blocks in the rotation order in (b), and the two loop kinds in
the rotation order in (c). Arbitrary loop lists and orders of the
antiperiod language of
[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|L11668]],
which contains sources of unbounded period and minimum, remain open.

## What was on file and what is new

The three cards hold the exclusions under their inputs, and none
cites a claim that supplies them.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
gives the logarithmic input once $K\ge29$, and L13628(1a) the floors.
The
[[research/consequences_of_joined_claims|page on statements that follow by joining claims]]
joins them with the three families and derives the three exclusions
with no hypothesis, through Dusart's published bound, with the same
counts and thresholds as the proof here.

The lemma `lem_rising_cycles` in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex` says that every
positive integer cycle other than $\{1,2\}$ has a rising block, a
segment of its shortcut parity word whose multiplier exceeds three. It
uses no estimate for linear forms in logarithms. The
[proof](_proof.md) shows that the members of (b) with no such segment
are exactly those with $c\le3p$, $s-c\le3p$ and $s\le5p$, so the
lemma already excludes them. The proof of
[[theory/g0_cycles/L15019_mixed_christoffel_words/_index|L15019]]
uses the same argument. In the displayed tiling of (b), the
blocks have slopes on both sides of $\log_32$. A different tiling
can meet L15019. For instance, with $s=2$, $p=1$, and $c=1$,
$110|101|10100$ also reads $11010|11010|0$. The words of
(a) and (c) contain three consecutive exponents $1$, a rising
block. Here L14600 covers (a), (c), and the members of (b)
with $c>3p$, $s-c>3p$, or $s>5p$ without Dusart's bound.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library's cards and the paper's parts were
searched for `L11668`, `L11669`, `L11673` and `L11674`, and the ledger
for `antiperiod` and `Christoffel`. Besides their own cards they are
cited by the refuted statement L11675, by L11676 and L11678, by research pages of the
antiperiod-admission, rotation-eliminant, phase-admission and phase-certificate sketches,
by the library's card on Rhin's paper, and by the page on joined
claims named above. Besides that page and the research pages that
link this card, none of them joins the three families with L13505,
L13628 or L14600. No claim or page states the three exclusions
without both their inputs and Dusart's bound. The lemma on rising
blocks on cycles was found by reading the paper's part on rising
blocks, not by these strings. No search of the literature outside the
repository was made.

## Standing

Proved, tier 0, author-recorded by Plasma AI. No verification record
under the verification rules is filed.

- **Where the statement came from.** The discharge of the hypotheses of
  L11669 to L11674 by L13505(b) and L13628(1a) comes from a working text
  written by Claude Fable 5.2.
- **Who read it.** A second reader, a separate fresh-context session of
  Claude Opus 5.5 or 5.6 charged to
  refute the text, checked that discharge and found that it holds.
- **Derived here.** The card's author, a separate session of Claude Opus 5.5 or 5.6 that took no part in
  the working text or its check, derived the proof on this page,
  including the route through L14600, which the second reader did not
  check.
- **Read before filing.** A further separate fresh-context session of
  Claude Opus 5.5 or 5.6 rederived
  each step of the proof and ran its evidence before the card was filed.
  That reading is not a review under the verification rules and confers
  no tier.
- **Independence.** Every reader named here is a language model in its
  own context, and none is a human reader. The working text is from
  Claude Fable 5.2, and its readers are a different model, Claude Opus.
  The card's author and the reader before filing are one model family
  with the second reader, in separate contexts. No step of the card was
  read once without being derived.

**Dependency roles.**
L11669, L11673 and L11674 (tier 0) supply the three exclusions under
their inputs, and
[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|L11668 (tier 0)]]
supplies that the antiperiod words of (a) and (c) are primitive of
period $2t$.
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600 (tier 0)]]
supplies $\Lambda>A^{-13.3}$; it rests on L2920 and L2921 (tier 0) and
on Khinchin's Theorems 13 and 19, held in the library at read status
claims checked.
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
supplies, in clause (1a), $K\ge12276$ and that every $x<2^{24}$ reaches
$1$; that clause rests on L13496 (tier 1) and its own finite
certificate, and uses neither of the hypotheses (H68), (H71) nor any
non-effective input of its Part 2.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0)]]
gives the second route through its clause (b), which also rests on
Dusart's published bound.

## How to verify

Read the [proof](_proof.md). Then run the
[[theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/evidence/_index|evidence program]],
which checks the floor comparisons and tests the small members of the
three families directly.

## Roadmap

Nothing is open for the three families. Arbitrary loop lists remain
open in the
[[research/g0_cycles/nonaffine_words/antiperiod_admission/_index|antiperiod-admission sketch]].
