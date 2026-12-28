---
name: theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero
desc: |
  Among v, 3v+1, 9v+4 and among v, 3v+2, 9v+8 the outer two
  paths never coalesce while the middle one is still apart, so
  the split isolating the middle path has weight zero.
  Every invariant satisfies a quadratic identity on each
  triple. Which splits have weight zero in general is open.
tags: []
sources: []
id: L14659
statement: |
  Let T(2x)=x, T(2x+1)=3x+2 on the integers. Use coalescence,
  attainable splits and the weights w_A of L14561 for lists
  of distinct maps v->3^a v+I with integers a>=0 and I. Put
  F(v)=3v+1, so F^2(v)=9v+4, and H(v)=3v+2, so H^2(v)=9v+8.
  (a) For every integer v, F(v) coalesces at date 1 with v
  if v is odd and with F^2(v) if v is even. For every integer
  v other than -1 the first date at which two of v, H(v),
  H^2(v) coalesce is nu_2(v+1)+2, and at this date H(v)
  coalesces with exactly one of the others. At v=-1 no two of
  them ever coalesce.
  (b) In the lists v, F, F^2 and v, H, H^2 the split isolating
  the middle map is not attainable and has weight zero. The
  same holds in every finite list containing M, FM, F^2 M,
  or M, HM, H^2 M, for a map M as above: a split separating
  the middle map from both others has weight zero.
  (c) Let f be real on the positive integers with f(Tx)=f(x)
  for every x. Then for every v>=1
  (f(3v+1)-f(v))(f(3v+1)-f(9v+4))=0 and
  (f(3v+2)-f(v))(f(3v+2)-f(9v+8))=0.
  (d) For a finite list and a split A,A^c call a 2-adic
  integer v uncrossed if no index of A ever coalesces with an
  index of A^c at v. If the set of uncrossed v is countable,
  then w_A=0. It is empty for the split isolating F in
  v, F, F^2, where one date crosses every residue. It is {-1}
  for the split isolating H in v, H, H^2, where no date does.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14558, L14561]
created: 2026-12-24T11:12:42Z
updated: 2026-12-26T03:08:32Z
---

# theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_proof|_proof]]: One step of the first triple merges the middle path by parity.
An odd step returns the second triple to its own shape and an
even step leads to the first. Two classes that stay distinct
do so on an uncountable set of inputs.

[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/evidence/_index|evidence/]]: Enumeration of integers and residues checks the coalescence
dates of the two triples and the finite form of the additive
distances. A search over triples in a finite range finds a
certificate of positive weight for every other split.

***

**Among $v,\ 3v+1,\ 9v+4$, and among $v,\ 3v+2,\ 9v+8$, the two
outer paths never join each other while the middle path is still
apart from both.**

## Statement

On the integers let $T(2x)=x$, $T(2x+1)=3x+2$. For finite lists of
distinct maps $v\mapsto3^av+I$ with integers $a\ge0$ and $I$ use
coalescence, attainable splits and the weights $w_A$ of
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]].
Two paths coalesce when their sites and their adjusted odd counts
agree at a common date. Put
$$
 F(v)=3v+1,\quad F^2(v)=9v+4,\qquad H(v)=3v+2,\quad H^2(v)=9v+8 .
$$

* **(a)** For every integer $v$, $F(v)$ coalesces at date 1 with $v$
  if $v$ is odd and with $F^2(v)$ if $v$ is even. For every integer
  $v\ne-1$ the first date at which two of $v,H(v),H^2(v)$ coalesce
  is $\nu_2(v+1)+2$, and at this date $H(v)$ coalesces with exactly
  one of the others. At $v=-1$ no two of them ever coalesce.
* **(b)** In the lists $v,F,F^2$ and $v,H,H^2$ the split isolating
  the middle map is not attainable and has weight zero. The same
  holds in every finite list containing $M,FM,F^2M$, or
  $M,HM,H^2M$, for a map $M$ as above: a split separating the
  middle map from both others has weight zero.
* **(c)** Let $f$ be real on the positive integers with
  $f(Tx)=f(x)$ for every $x$. Then for every $v\ge1$
  $$
   \bigl(f(3v+1)-f(v)\bigr)\bigl(f(3v+1)-f(9v+4)\bigr)=0,\qquad
   \bigl(f(3v+2)-f(v)\bigr)\bigl(f(3v+2)-f(9v+8)\bigr)=0 .
  $$
* **(d)** For a finite list and a split $A,A^c$ call a 2-adic
  integer $v$ *uncrossed* if no index of $A$ ever coalesces with an
  index of $A^c$ at $v$. If the set of uncrossed $v$ is countable,
  then $w_A=0$. It is empty for the split isolating $F$ in
  $v,F,F^2$, where one date crosses every residue. It is $\{-1\}$
  for the split isolating $H$ in $v,H,H^2$, where no date does.

## What it says

The weights of L14561 resolve the coalescence distance into splits,
and a split of weight zero never occurs as the last partition of a
list. By (b) such splits exist already for three maps.

In the two lists of (b) weight zero is the same as additivity of the
distance along the list. By the distance formula of L14561 for three
maps the split isolating the middle map has weight
$\tfrac12(d_{12}+d_{23}-d_{13})$. With the constants $L(a,I)$ of
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
this is $L(1,1)-\tfrac12L(2,4)$ for $v,F,F^2$ and
$L(1,2)-\tfrac12L(2,8)$ for $v,H,H^2$. The equalities
$L(2,4)=2L(1,1)$ and $L(2,8)=2L(1,2)$ are instances of L14558 (e): at
$(a,I)=(1,1)$ and $(2,4)$ it gives $L(1,1)=\tfrac12L(2,2)$ and
$L(2,4)=L(2,2)$, and at $(1,2)$ and $(2,8)$ it reads
$L(1,2)=\tfrac12L(1,1)+\tfrac12L(1,2)$ and
$L(2,8)=\tfrac12L(2,4)+\tfrac12L(2,8)$. So
$L(2,8)=L(2,4)=L(2,2)=2L(1,1)=2L(1,2)$. These are cases of equality
in the triangle inequality of L14558.

By [[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]],
under the Subspace Theorem, the sections of a nonconstant invariant
satisfy no nontrivial linear relation. Clause (c) shows that they do
satisfy polynomial relations of degree two, for every invariant and
with no hypothesis. The pattern $x,y,x$ with $x\ne y$ never occurs
on either triple.

A split has weight zero whenever some date crosses every residue,
that is, whenever at that date an index of $A$ has coalesced with
one of $A^c$ at every residue. The first triple is of this kind. The
second shows that the condition is not necessary: at every date
$N\ge1$ the residues $-1$ and $2^{N-1}-1$ modulo $2^N$ still have
three classes. Clause (d) replaces the condition by a weaker one,
which covers both.

On the page on [[research/g2_divergence/observing_escape|observing escape]]
the weight of a split is a factor of the limiting scaled probability,
under the Subspace Theorem, that the two groups meet at an odd site
with unequal first dates. For the splits in (b) this limit is zero.

For four maps there are splits of weight zero that contain neither
shape. An example is $v,\ v+1$ against $3v+1,\ 3v+4$: for odd $v$
the paths of $v$ and $3v+1$ coalesce at date 1, and for even $v$
those of $v+1$ and $3v+4=F(v+1)$ do.

## What it does not give

It computes no distance: the equalities above relate constants whose
values are not known. It does not characterize the splits of weight
zero, and the converse of the first assertion of (d) is not proved.

The identities in (c) hold for constant functions, so they cannot
decide whether every invariant is constant. Negating the input and
the intercepts carries $T$ to the shortcut form of $3x-1$. The same
argument then applies to $v,3v-1,9v-4$ and $v,3v-2,9v-8$ for that
map, which has nonconstant invariants.

## What was on file and what is new

L14561 bounds the frequency of unattainable splits but names none.
L14562 finds one attainable split that isolates an index. The
paper's section on several tracks
(`paper/parts/p02_two_starts/several_tracks.tex`) notes that among
nine consecutive starts there is a pair $8z+4,8z+5$ that reaches
$3z+2$ in three steps with one odd step each, so some pair has
coalesced by date 3. The proof of
[[theory/models_computation/relational_induction/L13792_binary_suffix_closure/_index|L13792]]
uses $b(3x+1)=b(x)$ for an invariant $b$ and odd $x$, which is one of
the two cases of the first identity in (c).

L14558 (e) gives, as shown under What it says, the equalities
$L(2,4)=2L(1,1)$ and $L(2,8)=2L(1,2)$. By L14558 (b) the maps
$M,FM,F^2M$ have the same distances as $v,F,F^2$, and
$M,HM,H^2M$ the same as $v,H,H^2$. So in a list containing such a
triple the distance formula of L14561 gives total weight zero to the
splits that separate the middle map from both others. Clause (b)
therefore follows in a few lines from L14558 and L14561. No page on
file draws that conclusion or names a split of weight zero. The
clause is stated for these lists, and the proof here takes it from
(a) and uses no distance.

The meetings of sites in (a) are on file in the coordinate $y=v+1$.
There the two triples are $a,3a-1,9a-4$ and $w,3w,9w$, and the page
on
[[research/cofactor_approximation/separation_and_comparison/_index|adjacent ladder pairs]]
shows that the middle path joins one neighbor by date $\nu_2(w)+2$.
It draws no conclusion on weights, distances or invariants. The
identities (c) follow from these meetings at once.

New here: the agreement of the counts and the exact first date in
(a); the identities (c) as stated for every invariant; and the
condition (d).

**The search behind "new".** Run on 2026-12-24 over the ledger
`wiki/lemmas.md` through L15049, the pages under `wiki/theory` and
`wiki/research`, the library's cards and the paper's parts, for the
strings "9v+4",
"9v+8" and "9v-4", also with any other letter in place of v,
"3w,9w", "L(1,1)", "L(1,2)", "L(2,2)", "L(2,4)", "L(2,8)"
and the same constants with subscripts, "weight zero",
"unattainable", "attainable split", "middle map", "middle path",
"middle trajectory", "uncrossed", "equality in the triangle",
"quadratic relation", "quadratic identity" and "b(3x+1)". The cards
and proof pages of L14561, L14562 and L14563 were read in full, with
the statements of L14558, L14559, L14560, L14564 and L14565 and the
pages on the
[[research/basin_section_rigidity/kernel_geometry|metric of disagreement]]
and on [[research/g2_divergence/observing_escape|observing escape]].
Besides the pages above the search found no split of weight zero,
and besides L14558 (e) no equality between constants of different
pairs. No search of the literature outside the repository was made.

## Standing

Proved, tier 0, recorded by the card's author. No review under
`docs/verification.md` is filed. All inputs are at tier 0. No clause
uses the Subspace Theorem or another cited theorem. Every session
named below is a session of Claude Opus (versions 5.5 and 5.6).

- **The source.** The first triple and its identity come from a
  referee's report on a working text about the weights of splits.
- **Its reader.** A second reader, a separate session in a fresh
  context, read that report with the charge to refute it. The
  second reader rederived the first triple, and the second triple
  and the condition (d) come from its report.
- **Derived for the card.** The card's author, a separate session
  that took no part in the report or in its reading, derived every
  step of the proof for the page, with a different argument for (d).
- **Read again before filing.** A further separate session in a
  fresh context rederived each step of the proof page and ran the
  evidence program. That reading is not a review under
  `docs/verification.md` and confers no tier.
- **Read once, not derived.** The clauses of L14558 and L14561 that
  the proof uses were read and are used as stated. The proofs behind
  them were not derived again, among them the bound of L14181 for
  three paths, on which the weights rest.
- **Independence.** Every reader is a language model in its own
  context, and none is a human reader. The writer of the report,
  its reader, the card's author and the later reader are one model
  family in separate contexts.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
supplies, for (d), the fact that the fair mean of the absolute count
gap of two distinct maps tends to their distance, which is at least
one. Its clause (e) gives the equalities of constants quoted under
What it says, which no clause here uses.
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
supplies the remaining maps after a prefix and the fact that a
weight is positive exactly when its split is attainable. Its formula
for a distance as a sum of weights is used only in the remark under
What it says. Its test formula, which assumes the Subspace Theorem,
is not used.

## How to verify

In the [proof](_proof.md) check one step of each triple for both
parities, and the argument for (d) that a prefix with exactly two
classes has uncountably many continuations on which they stay apart.
The
[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/evidence/_index|evidence program]]
checks (a), the finite form of (b) and the finite form of the
equalities $L(2,4)=2L(1,1)$ and $L(2,8)=2L(1,2)$ by enumeration.

## Roadmap

Two questions on the shape of the splits of weight zero are open.

1. Let a split of a finite list of integer maps have weight zero. Is
   the set of uncrossed 2-adic integers finite, and are its members
   rational? Clause (d) gives the converse: a finite set gives
   weight zero.
2. For three integer maps, is a split of weight zero always the one
   isolating the middle map of $M,FM,F^2M$ or of $M,HM,H^2M$? By
   [[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_index|L14658]]
   a rational point certifies positive weight. The evidence program
   finds such a point for every split of every triple that contains
   the identity and has exponents at most 3 and intercepts at most
   120 in absolute value, except for these two splits.

To recognize weight zero by searching prefixes, one would also
need a stopping rule. Even a single infinite path with rational
digits could have arbitrarily long finite branches beside it.
