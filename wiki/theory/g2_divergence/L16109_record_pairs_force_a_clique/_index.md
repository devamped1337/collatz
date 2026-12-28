---
name: theory/g2_divergence/L16109_record_pairs_force_a_clique
desc: |
  Synchronous digit comparisons covering even a restricted set
  of strict record pairs contain an infinite directed clique.
  The vertices need not follow one orbit.
tags: []
sources: []
id: L16109
statement: |
  Take T(2u)=u, T(2u+1)=3u+2 on positive integers, theta=log_2 3,
  B>=1, A>1, g(t) tending to infinity and 0<=h(x)=o(log x).
  Test (x,y) if y=T^t x exceeds all previous sites for some t>=1
  with t>=h(x), A<y/x<g(t), x=y=5 mod 12, all sites through t
  above B and prime to three, and every subinterval of s
  departures through that step has odd count within g(t) of
  s/theta. Let R combine by any Boolean function finitely many
  finite automata reading pairs of canonical numerals in any
  integer bases >=2, one base per machine, aligned at equal powers
  with high padding by zeros or a distinct marker. If R contains
  all tested pairs there are x_1<x_2<... with R(x_i,x_j) for i<j.
  Thus no such R is contained in a finite union of relations
  without infinite forward chains.
  For bases prime to three the conclusion holds also with 11
  replacing 5 and either of these extra tests. (a) For fixed
  1<=c<theta require T^i x>x for 1<=i<=t and T^i y>y for
  1<=i<=floor(c log_2 y). (b) Set h=0 and require a later
  visit to any fixed positive w prime to three, staying above
  B through that visit if w>B. In (b) the vertices visit w.
  In each version a countable family of such covering relations
  admits one increasing sequence with each relation holding
  on all forward pairs of some tail depending on the relation.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16109_record_pairs_force_a_clique

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16109_record_pairs_force_a_clique/_proof|_proof]]: Splice padded runs through minimum-rank images. Build the
required numeral extensions by repeating one parity word,
controlling the leading digits, and preserving the low digits.

[[theory/g2_divergence/L16109_record_pairs_force_a_clique/evidence/_index|evidence/]]: Check binary record pairs and their cross comparisons, one
simultaneous binary and ternary pair, and three target visits.

***

**Even on nearly balanced paths, a finite Boolean combination of
synchronous digit comparisons covering the record pairs contains
an infinite directed clique.**

## Statement

On the positive integers use $T(2u)=u$, $T(2u+1)=3u+2$ and write
$\theta=\log_2 3$. Fix $B\ge1$, $A>1$, $g(t)\to\infty$, and
$0\le h(x)=o(\log x)$. A tested pair $(x,y)$ has a witness $t\ge1$ with

- $y=T^t x>T^j x$ for $0\le j<t$, $t\ge h(x)$, and $A<y/x<g(t)$,
- $x\equiv y\equiv5\bmod 12$, with every site from $x$ through $y$
  above $B$ and prime to three,
- odd count within $g(t)$ of $s/\theta$ on each contiguous block
  of $s$ departures in the first $t$ steps.

Each comparison uses a finite automaton on a pair of canonical
positive numerals in one integer base $b\ge2$. Align equal powers
and pad the high end of the shorter word with zeros or a separate
symbol. Either reading direction is allowed. A relation $R$ may
combine finitely many answers by any Boolean function, using
different bases.

If $R$ contains every tested pair, some $x_1<x_2<\cdots$ satisfy
$R(x_i,x_j)$ for every $i<j$. Consequently $R$ cannot be contained
in a finite union of relations each admitting no infinite forward
chain.

When all bases are prime to three, the same result holds with
$11$ replacing $5$ modulo $12$ and either one of two restrictions.

1. Fix $1\le c<\theta$. Require $T^i x>x$ for $1\le i\le t$ and
   $T^i y>y$ for $1\le i\le\lfloor c\log_2 y\rfloor$.
2. Set $h=0$. Require a visit after $y$ to a fixed positive
   $w$ prime to three. If $w>B$, also require all sites to stay
   above $B$ through that visit. Every clique vertex can be taken
   to visit $w$.

For each fixed test, a countable family of covering relations
of the indicated kind has a common increasing sequence. Each
relation holds on all forward pairs from some tail of the sequence.

## What it says

The [[research/spine_potential/no_divergent_orbit_l529/leads/record_jump_termination/_index|record-jump criterion]]
asks for finitely many well-founded relations covering the
transitive closure of first strict records. This closure is
exactly the strict record pairs, by listing successive maxima.
Taking the union rules out a finite family of well-founded
digit comparisons even on the restricted pairs above.
Restriction 2 with $w=1$ already forces the obstruction among
starts reaching one.

## What it does not give

Only the comparisons hold on the cross pairs of the clique.
The construction gives no infinite trajectory and leaves
unrestricted comparison relations open. The two extra
restrictions are separate. The tail need not be uniform in
the countable family.

## What was on file and what is new

[[theory/g2_divergence/L13559_pumping_record_pairs/_index|L13559]]
constructs record pairs for tests on digit data.
[[theory/models_computation/L5451_deterministic_comb_criterion/_index|L5451]]
tests a given deterministic binary relation for a clique.
[[theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits/_index|L14156]]
and [[theory/models_computation/L15203_no_synchronous_separator_of_orbit_pairs/_index|L15203]]
give obstructions for comparisons covering orbit pairs.
Here the restricted record pairs themselves force an infinite
clique for a Boolean combination across bases. A two-cycle alone
would allow two well-founded pieces.

**The search behind "new".** The comparison covers the claim
ledger for synchronous relations, record pairs, and cliques,
and the record-jump proposal. The shared-prefix construction
is related to the representation of cliques by
[[../library/bergstraesser_ganardi_lin_zetzsche_2022_ramsey_quantifiers_automatic_structures/_index|Bergsträßer, Ganardi, Lin, and Zetzsche]].
No outside priority is claimed.

## Standing

Proved, tier 0. The card author (GPT-6) read the working argument
on record comparisons and independently derived the state selection,
the two residue constructions, and the target restriction.
This is an author check. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof supplies the finite-state,
arithmetic, and infinite selection arguments directly.

## How to verify

In the [proof](_proof.md) check the suffix image in Section 1,
the order of the parameter choices in Sections 2–4, and the two
progressions in Section 5. The
[[theory/g2_divergence/L16109_record_pairs_force_a_clique/evidence/_index|finite checks]]
compare complete runs on genuine and cross pairs and check
the residue constructions.

## Roadmap

The stated obstruction is complete. The record-jump criterion
still allows comparisons using more than the specified digit tests.
