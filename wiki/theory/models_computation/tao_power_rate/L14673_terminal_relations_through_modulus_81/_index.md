---
name: theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81
desc: |
  If an invariant function has f(3w+1)=f(w) for all large w in
  one residue class modulo 3^b, with b at most 4, it is
  constant. An equality of any two sections with different
  labels implies such a relation for some b. The cases with b at
  least 5 are not covered. No published theorem is assumed.
tags: []
sources: []
id: L14673
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on the positive integers. Let f
  be a function on the positive integers with values in any
  set and f(Tx)=f(x) for all x.
  (a) Let 0<=b<=4 and 0<=K<3^b, which gives 121 pairs (b,K).
  If f(3w+1)=f(w) for all sufficiently large integers
  w=K mod 3^b, then f is constant.
  (b) Let (a,I) and (a',I') be different pairs of integers
  with a,a'>=0, 0<=I<3^a and 0<=I'<3^a'. If
  f(3^a n+I)=f(3^a' n+I') for all sufficiently large
  integers n, then there are integers b>=0 and 0<=K<3^b with
  f(3w+1)=f(w) for all sufficiently large integers
  w=K mod 3^b.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L5050, L14558, L14672]
created: 2026-12-24T10:46:02Z
updated: 2026-12-24T13:04:40Z
---

# theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/_proof|_proof]]: A stored certificate derives f(3n+1)=f(3n+2) from each of 121
relations. Two different labels with equal images under one
binary letter have the form (b+1,3K+1) and (b,K), and a
coalescing binary word leads every pair of labels to such a
pair.

[[theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/evidence/_index|evidence/]]: A stored file holds a finite derivation for each of the 121
terminal relations with b at most 4. The program replays every
step in exact arithmetic. It also finds a coalescing word for
each of the 780 pairs of labels of level at most three.

***

**An invariant function that agrees at $w$ and $3w+1$ for all large
$w$ in one residue class modulo 81 is constant, and every equality
of two different sections leads to an agreement of this kind
modulo some power of three.**

## Statement

On the positive integers let $T(2x)=x$, $T(2x+1)=3x+2$. Let $f$
be a function on the positive integers, with values in any set,
such that $f(Tx)=f(x)$ for every $x$.

* **(a)** Let $0\le b\le4$ and $0\le K<3^b$. These are 121 pairs
  $(b,K)$. If $f(3w+1)=f(w)$ for all sufficiently large integers
  $w\equiv K\pmod{3^b}$, then $f$ is constant.
* **(b)** Let $(a,I)\ne(a',I')$ be pairs of integers with
  $a,a'\ge0$, $0\le I<3^a$ and $0\le I'<3^{a'}$. If
  $f(3^an+I)=f(3^{a'}n+I')$ for all sufficiently large integers
  $n$, then there are integers $b\ge0$ and $0\le K<3^b$ with
  $f(3w+1)=f(w)$ for all sufficiently large integers
  $w\equiv K\pmod{3^b}$.

## What it says

Call the hypothesis of (a) the *terminal relation* $(b,K)$. In the
notation of
[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_index|L14672]]
it says that the sections with labels $(b,K)$ and $(b+1,3K+1)$
agree for all large $n$. The name comes from (b). Follow two
different sections along a binary word until they become the same
section. The two labels just before the last letter are always
$(b+1,3K+1)$ and $(b,K)$ for some $b$ and $K$.

So (b) reduces the comparison of all pairs of labels, of every
level, to one family with two parameters, and (a) settles the
members with $b\le4$. If the binary word can be chosen so that
$b\le4$, then the two sections of a nonconstant invariant
function differ at infinitely many $n$.

Clause (a) also has a direct reading. For a nonconstant invariant
function, each residue class modulo 81 contains infinitely many
$w$ with $f(3w+1)\ne f(w)$.

## What it does not give

Clause (a) is a finite statement and is certified for $b\le4$
only. Nothing is claimed for $b\ge5$. Clause (b) gives no bound
for $b$ in terms of the two labels. The two clauses therefore do
not show that all sections of a nonconstant invariant function
are different. Whether such a function exists is open.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559 (c)]]
gives (a) for every $b$, and more, but assumes the finite-place
rational Subspace Theorem. So does the linear independence of all
sections in
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]],
which contains (a) for real values and every $b$. The conclusions
of L14562 that do not assume the theorem concern fair binary digits
and say nothing about the values of $f$. Under the theorem (b) is
contained in L14559 (c) as well, since its hypothesis then makes $f$
constant. The present claim does not use that theorem.
L14672 covers the 13 terminal relations with $b\le2$, since
their labels have level at most three. The coalescence of two
sections along a binary word is on file: the
[[research/basin_section_rigidity/section_span|section-span page]]
and
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
treat it, and
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
follows the classes of coalesced maps of a finite family along a
common string of low bits. None of them states the form of the two
labels before the last letter, which is what (b) adds. So the
claim adds two things: (a) without the Subspace Theorem for the
27 relations with $b=3$ and the 81 with $b=4$, and the reduction
(b).

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, the theory and research pages, the library's
cards and the sources under `paper/parts` were searched for the
strings "f(3w+1)", "f(3n+1)=f(n)", "f(n)=f(3n+1)", "f(3x+1)=f(x)",
"b(3x+1)=b(x)", "b(3n)=b(n)", "terminal relation", "modulo 81",
"eventual equality", "section word", "coalescing word",
"right congruence", "formal labels", "distinct reduced labels" and
"affine sections", and for every page that cites L5050, L14559 or L14562. The cards and proofs of
L14558, L14559, L14561 and L14562 were read in full, with the
statements of L14560, L14563, L14564 and L14565. For odd $w$ the map
gives $f(3w+1)=f(w)$, which the proof of L13792 uses. The
[[research/models_computation/exact_invariants_and_burst_ranks/_index|page on exact invariants]]
has this equality for every $w$ when $f$ is periodic, and the proof of
[[theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit/_index|L14382]]
has it off a set of density zero. No page takes this equality for all
large $w$ in one residue class modulo a power of three as the
hypothesis of a result that does not assume the Subspace Theorem, and
none gives the form of the last step before two sections coalesce. No
search of the literature outside the repository was made.

## Standing

Proved, tier 0. No review under `docs/verification.md` is filed.
Clause (a) rests on a stored certificate of 121 finite derivations,
which the evidence program checks in exact arithmetic. No published
theorem is assumed.

**Where the statement and the proof come from.** The card's author
did not find the proof. The statement and its argument are from a
working text written by Claude Fable 5.2. A second reader, a
separate fresh-context session of Claude Opus (versions 5.5 and
5.6) charged to refute that text, reported on the
argument. The card's author, a separate session of Claude Opus (the
same two versions) that took no part in the working text or in its
check, derived the proof for this card. The
[proof page](_proof.md) derives the reading of a terminal relation
as a relation of labels, the lemma on one binary letter, the word
identity and clause (b). The 121 derivations behind clause (a) are
not written out by hand. A closure search found them, and the
proof relies only on the replay of the stored file by the evidence
program. No step is taken from the working text on a reading alone.
Before the card was filed, a further separate fresh-context session
of Claude Opus (the same two versions) rederived the lemma on the
last letter, the word identity and the use of L14558 (c), ran the
evidence, and replayed the stored file with a program written
separately from the description of its layout. That program is not
in the repository. That reading is not a review under
`docs/verification.md` and confers no tier.

**Independence.** Every reader named here is a language model in
its own context, and none is a human reader. The second reader,
the card's author and the reader of the proof page are a different
model from the writer of the working text. Among themselves they
are one model family in separate contexts.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_index|L14672]]
(tier 0) supplies, in Sections 1 and 2 of its proof, the action of
substitutions on labels and the three rules of derivation. Its
statement is not used.
[[theory/models_computation/L5050_eventual_unit_section_rigidity/_index|L5050]]
(tier 0) turns $f(3n+1)=f(3n+2)$ for all large $n$ into constancy
in (a).
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (c)]]
(tier 0) supplies in (b) one start at which two different affine
maps coalesce. That clause assumes no published theorem. Each of
the three is used as stated here. L14559, L14561 and L14562 give
context and are not premises.

## How to verify

Read the [proof](_proof.md). For (a) run the
[[theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/evidence/_index|evidence program]]
and read its functions `replay` and `Partition.grow`, which decide
what counts as a derivation. For (b) check the case distinction on
the parities of the two numbers $J$ and $J'$.

## Roadmap

- [ ] Prove (a) for every $b$. With (b) this would show, without
  the Subspace Theorem, that all sections of a nonconstant
  invariant function are different.
- [ ] Bound $b$ in (b) in terms of the two labels.
