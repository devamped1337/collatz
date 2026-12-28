---
name: theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct
desc: |
  The 40 sections f(3^j n+s) with j at most 3 of a nonconstant
  invariant function are pairwise different at infinitely many n.
  The proof is a finite derivation for each of the 780 pairs and
  assumes no published theorem. Labels of higher level are not
  covered.
tags: []
sources: []
id: L14672
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on the positive integers. Let f
  be a function on the positive integers with values in any
  set and f(Tx)=f(x) for all x. Let (j,s) and (j',s') be
  different pairs of integers with 0<=j,j'<=3, 0<=s<3^j and
  0<=s'<3^j'. If f(3^j n+s)=f(3^j' n+s') for all
  sufficiently large integers n, then f is constant. Hence,
  if f is not constant, the 40 functions n->f(3^j n+s) with
  0<=j<=3 and 0<=s<3^j are pairwise different, and any two
  of them differ at infinitely many n.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L5050]
created: 2026-12-24T10:42:38Z
updated: 2026-12-24T13:04:40Z
---

# theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_proof|_proof]]: Substituting 3n+r or 2n+r into a section gives another
section. From an equality of two sections for large n,
substitution and residue classes lead in finitely many steps
to f(3n+1)=f(3n+2) for large n, and L5050 concludes.

[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/evidence/_index|evidence/]]: A search closes each of the 780 equalities of two sections
under the rules of the proof and writes out a derivation. A
separate routine checks every step of every derivation. The
action on labels is compared with the map on integers.

***

**Two different sections of level at most three of a nonconstant
invariant function differ infinitely often. The proof uses no
published theorem.**

## Statement

On the positive integers let $T(2x)=x$, $T(2x+1)=3x+2$. Let $f$
be a function on the positive integers, with values in any set,
such that $f(Tx)=f(x)$ for every $x$. Let $(j,s)$ and $(j',s')$
be different pairs of integers with
$$
 0\le j,j'\le3,\qquad 0\le s<3^j,\qquad 0\le s'<3^{j'} .
$$
If $f(3^jn+s)=f(3^{j'}n+s')$ for all sufficiently large integers
$n$, then $f$ is constant. Hence, if $f$ is not constant, the 40
functions $n\mapsto f(3^jn+s)$ with $0\le j\le3$ and
$0\le s<3^j$ are pairwise different, and any two of them differ at
infinitely many $n$.

## What it says

Call $(j,s)$ a *label* of level $j$. There are $1+3+9+27=40$
labels of level at most three, and 780 pairs of them. For each
pair the equality of the two sections for large $n$ leads, by
finitely many substitutions and distinctions of residue classes,
to $f(3n+1)=f(3n+2)$ for large $n$. That equality forces $f$ to be
constant by
[[theory/models_computation/L5050_eventual_unit_section_rigidity/_index|L5050]].

The [[research/basin_section_rigidity/section_span|exact normalization of section words]]
turns a function $n\mapsto f(An+r)$ with $A=2^i3^k$ and
$0\le r<A$ into a section with a label. The 155 words of length at most
three in the sections by 2 and 3 have exactly these 40 labels. So
for a nonconstant invariant two such words of length at most
three give the same function only if they have the same label.

For the indicator of the starts that reach 1, equality of any one
of the 780 pairs of sections for all large $n$ is equivalent to
the conjecture.

## What it does not give

Labels of level four and more are not covered. The derivations
say nothing about how often two sections differ, and nothing
about linear relations among three or more sections. Whether a
nonconstant invariant function exists is open, so the claim does
not decide the conjecture.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559 (c)]]
gives the conclusion for labels of every level, and L14559 (b)
gives the number of disagreements, but both assume the
finite-place rational Subspace Theorem.
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
is stronger again under the same theorem: for a nonconstant real
invariant function the constant 1 and all sections $f(3^an+I)$
are linearly independent over $\mathbb R(n)$, and an equality of
two sections for all large $n$ is one such relation.
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
carries that to the affine group, again under the theorem. The two
conclusions of L14562 that do not assume it, the attainable split
with one index on one side and the strict negative type of the
metric, concern fair binary digits and say nothing about the values
of $f$. So wherever the Subspace Theorem is assumed, the present
conclusion is contained in L14559 (c), and for real values in
L14562. What is added here is the proof without that theorem, for
pairs of the 40 labels of level at most three only.

Three of the 780 pairs are on file without that theorem, or follow
from a claim on file in one line. L5050 is the pair $(1,1),(1,2)$.
[[theory/models_computation/relational_induction/L13792_binary_suffix_closure/_index|L13792]]
treats the values at $u$ and $8u+3$ for odd $u$. With $u=2n+1$
these are the sections with labels $(1,2)$ and $(3,20)$, since
$8u+3=16n+11$ normalizes to $27n+20$. Its hypothesis is an
inequality on a finite interval, so for that pair it says more. It
also settles the pair $(0,0),(1,2)$. Eventual equality there says
that $f(2n+1)=f(3n+2)=f(n)$ for all large $n$, and this gives
$f(8u+3)=f(4u+1)=f(2u)=f(u)$ for all large $u$.
[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975]]
draws the same conclusion from ultimate periodicity of the
section $(1,2)$, a hypothesis on one section. For the pair
$(0,0),(1,2)$ and the indicator $G$ of the starts that reach 1 the
[[research/basin_section_rigidity/harmonic_criterion|harmonic criterion]]
needs less. It draws the conjecture from a finite sum of $1/n$ over
the $n$ with $G(n)=1$ and $G(2n+1)=0$, where $G(2n+1)=G(3n+2)$.

The three rules are also not new. The lemma `ik_neighbors` in
`paper/parts/p03_long_parity_words/joint_digits.tex` derives
relations between $f$ at two progressions by substitution, chains
and residue classes. It uses two other maps on the odd integers and
sums of differences in place of equality for large $n$.

The [[research/basin_section_rigidity/elimination_limits|finite countermodel to literal elimination]]
concerns the values of $f$ on a finite range of indices and does
not conflict with the present claim, whose hypothesis is an
equality for all large $n$.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, the theory and research pages, the library's
cards and the sources under `paper/parts` were searched for the
strings "f(3n+1)=f(3n+2)", "b(3n+1)=b(3n+2)", "b(3n)=b(n)",
"f(3n+1)=f(n)", "f(3x+1)=f(x)", "b(3x+1)=b(x)", "f(3^j n+s)",
"f(3^a n+I)", "f(An+s)", "eventual equality", "section word",
"unit ternary section", "formal labels",
"distinct reduced labels", "affine sections", "linearly independent
over", "prefix deletion", "digit deletion", "coalescing word",
"right congruence" and "ik_neighbors", for sections that are equal
or agree eventually without regard to case, and for every page that
cites L5050, L14559 or L14562. The cards and proofs of L14558,
L14559, L14561 and L14562 were read in full, with the statements
of L14560, L14563, L14564 and L14565 and the sections of
`paper/parts/p02_two_starts/several_tracks.tex` that L14561 and
L14562 cite. Every separation of two sections of an invariant
function found there assumes the Subspace Theorem, except the pairs
named above. No search of the literature outside the repository was
made.

## Standing

Proved, tier 0. No review under `docs/verification.md` is filed.
The finite derivations are found and then checked step by step by
the evidence program, and the proof rests on that computation. No
published theorem is assumed.

**Where the statement and the proof come from.** The card's author
did not find the proof. The statement and its argument are from a
working text written by Claude Fable 5.2. A second reader, a
separate fresh-context session of Claude Opus (versions 5.5 and
5.6) charged to refute that text, reported on the
argument. It checked derivations of the same 780 pairs, other than
the ones the evidence program finds, with code of its own. The
card's author, a separate session of Claude Opus (the same two
versions) that took no part in the working text or in its check,
derived the proof for this card. The
[proof page](_proof.md) derives the action on labels, the three
rules, the written example and the conclusion. The derivations
for the 780 pairs are not written out by hand: the evidence
program finds and checks them. No step is taken from the working
text on a reading alone. Before the card was filed, a further
separate fresh-context session of Claude Opus (the same two
versions) rederived each step of the proof page and the proof of
L5050, and ran the evidence. That reading is not a review under
`docs/verification.md` and confers no tier.

**Independence.** Every reader named here is a language model in
its own context, and none is a human reader. The second reader,
the card's author and the reader of the proof page are a different
model from the writer of the working text. Among themselves they
are one model family in separate contexts.

**Dependency roles.**
[[theory/models_computation/L5050_eventual_unit_section_rigidity/_index|L5050]]
(tier 0) supplies the last step: $f(3n+1)=f(3n+2)$ for all large
$n$ forces $f$ to be constant. It is used by its statement.
L14559, L14562 and the other claims named above give context and
are not premises.

## How to verify

In the [proof](_proof.md) check the action of the five
substitutions on labels and the three rules, and follow the
derivation for the pair $(0,0),(1,1)$, which is written out. Then
run the
[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/evidence/_index|evidence program]].
Its function `verify` is the part to read closely: it accepts a
derivation only if each step follows from earlier steps by one of
the rules.

## Roadmap

- [ ] Prove the same for labels of every level without the
  Subspace Theorem.
  [[theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/_index|L14673]]
  reduces this to a family of relations with two parameters and
  settles the first 121 of them.
- [ ] Give a derivation by hand for a whole family of pairs.
