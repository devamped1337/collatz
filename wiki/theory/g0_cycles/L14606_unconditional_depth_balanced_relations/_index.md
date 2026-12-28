---
name: theory/g0_cycles/L14606_unconditional_depth_balanced_relations
desc: |
  A primitive binary 3x+1 cycle above one with at least 4096 rows
  forces a balanced signed relation among its one-cut quotients, with
  the depth refinements of L12662 at its larger thresholds, with no
  theorem of Rhin: L14600 gives the gap bound that L12662 assumes.
tags: []
sources: []
id: L14606
statement: |
  Let a primitive positive ordinary binary 3x+1 cycle wholly above one
  have K rows, exponent total A and q=2K-A one cuts. At each one cut j
  let t_j be the number of following twos, s_j=t_(j-1)+1, and
  u_j=(x_j-1)/(2*3^(s_j-1)). If K>=4096, there is a nonzero vector
  epsilon in {-1,0,1}^q with sum epsilon_j=sum epsilon_j u_j=0. If
  K>=32768, such a vector can be chosen supported on one class s_j=a,
  with a in {1,2}. If K>=2^26, epsilon may also satisfy
  sum_{j:s_(j+1)=b} epsilon_j=0 for every positive integer b. This is
  L12662 with its hypothesis A log 2-K log 3>(2K)^(-14) removed;
  L14600 supplies it. The proof uses L14600, whose clause (b) uses
  Khinchin's Theorems 13 and 19 on continued fractions as published,
  and no theorem of Rhin. With Rhin's 1987 Proposition as published,
  which the card of L12662 names as the source of its hypothesis and
  which L328 states, the relations already follow from L12662; what
  this claim adds is the relations with no theorem of Rhin. No claim about K<4096 or a useful nonzero carry is
  included.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L12662, L14600, L328]
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:25:52Z
---

# theory/g0_cycles/L14606_unconditional_depth_balanced_relations

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14606_unconditional_depth_balanced_relations/_proof|_proof]]: Clause (c) of L14600 gives a gap above 2^(-9) K^(-14), which exceeds
(2K)^(-14), the hypothesis of L12662. L328 gives a gap above
ln 2/(360 K^13.3), which exceeds it too.

***

**A long binary $3x+1$ cycle forces a balanced signed relation among
its one-cut quotients, at every length from 4096 rows.**

## Statement

Let a primitive positive ordinary binary $3x+1$ cycle wholly above
one have $K$ rows, exponent total $A$ and $q=2K-A$ one cuts. At each
one cut $j$ let $t_j$ be the number of following twos,
$s_j=t_{j-1}+1$, and $u_j=(x_j-1)/(2\cdot3^{s_j-1})$.

* If $K\ge4096$, there is a nonzero $\varepsilon\in\{-1,0,1\}^q$ with
  $\sum\varepsilon_j=\sum\varepsilon_ju_j=0$.
* If $K\ge32768$, such an $\varepsilon$ can be chosen supported on
  one class $s_j=a$, with $a\in\{1,2\}$.
* If $K\ge2^{26}$, $\varepsilon$ may also satisfy
  $\sum_{j:s_{j+1}=b}\varepsilon_j=0$ for every positive integer $b$.

Binary means that every odd exponent is $1$ or $2$. No theorem of
Rhin is used.

## What it says

[[theory/g0_cycles/L12662_ordinary_depth_balanced_relations/_index|L12662]]
proves the three relations under the hypothesis
$\Lambda=A\ln2-K\ln3>(2K)^{-14}$, which its card reads from Rhin's
Proposition. Clause (c) of
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600]]
gives $\Lambda>2^{-9}K^{-14}$, which is larger, so the hypothesis
always holds. The relations come from integer spacing: the quotients
$u_j$ are too small and too many for all balanced subset sums to
differ.

## What it does not give

It says nothing about $K<4096$, and it does not supply a nonzero
carry that is useful for a descent. It does not exclude binary
cycles.

## What was on file and what is new

L12662 holds the relations under its hypothesis. Its card names
Rhin's published Proposition as the source of that hypothesis, and
its proof remarks that Rhin's bound $\Lambda\ge A^{-13.3}$ implies
it, so with that theorem the relations hold at every length from 4096
rows. New here: the relations with no theorem of Rhin, through
L14600.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library's cards and the paper's parts were
searched for `L12662` and `(2K)^(-14)`, and the ledger for relations
with coefficients in $\{-1,0,1\}$. L12662 is cited by three research
pages of the quotient-coupling sketch and by L12663, of which two of
the pages and L12663 link this card, and the bound
appears also in the proof of L12549. L12549 gives, under Rhin's
Proposition, a relation among the odd elements of a cycle, not among
the one-cut quotients $u_j$. No claim states the relations of L12662
without its hypothesis. No search of the literature outside the
repository was made.

## Standing

Proved, tier 0, author-recorded by Plasma AI. No verification record
under the verification rules is filed.

- **Where the statement came from.** The join comes from a working text
  written by Claude Opus 5.5 or 5.6, which removed the logarithmic hypotheses of L11672, L12662 and
  L11666 with the case split that L14600 states.
- **Who read it.** A second reader, a separate fresh-context session of
  Claude Opus 5.5 or 5.6 charged to
  refute the text, checked the join, by that route and by the route
  through L328, and found that it holds.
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
[[theory/g0_cycles/L12662_ordinary_depth_balanced_relations/_index|L12662 (tier 0)]]
supplies the relations under its hypothesis; its input L12358 enters
only through its statement.
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600 (tier 0)]]
supplies $\Lambda>2^{-9}K^{-14}$; it rests on L2920 and L2921 (tier 0)
and on Khinchin's Theorems 13 and 19, held in the library at read
status claims checked.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
gives the second route, $\Lambda>\ln2/(360K^{13.3})$, from Rhin's 1987
Proposition as published.

## How to verify

Read the [proof](_proof.md). It adds one comparison to the statements
it cites and has no evidence program of its own.

## Roadmap

Nothing is open for the stated relations. Selecting a useful carry
remains open in the
[[research/g0_cycles/normalized_quotient_coupling/_index|coupling sketch]].
