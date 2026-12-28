---
name: theory/models_computation/L14628_odd_base_automatic_invariants_are_constant
desc: |
  For odd p at least 3 and the maps px+1 and px-1, a function constant
  along orbits whose p-kernel is finite is constant on the positive
  integers. Its binary sections are among its base-p sections. The
  conclusion rests on Cobham's theorem. It gives no finite kernel and
  excludes no cycle or divergent orbit.
tags: []
sources:
  - Cobham, On the base-dependence of sets of numbers recognizable by finite automata, Mathematical Systems Theory 3 (1969), 186-192.
  - Allouche and Shallit, Automatic Sequences (2003), Theorem 6.6.2, p. 185, and Theorem 11.2.2, p. 350.
id: L14628
statement: |
  Let p>=3 be an odd integer and c in {1,-1}. On the integers
  x>=0 put T(x)=x/2 for even x and T(x)=(px+c)/2 for odd x. Let
  f be a function from the integers n>=0 to any set with
  f(T(n))=f(n) for every n>=1. For an integer b>=2 the b-kernel
  K_b(f) is the set of functions n -> f(b^e n+r), e>=0,
  0<=r<b^e, and f is b-automatic if K_b(f) is finite.
  (a) K_2(f) is contained in K_p(f). More exactly, let a>=0 and
  0<=s<2^a, let k be the number of odd terms among T^i(s),
  0<=i<a, and let r=T^a(s). Then 0<=r<p^k and
  f(2^a n+s)=f(p^k n+r) for every n>=0.
  (b) Assume Cobham's theorem for the bases 2 and p: a sequence
  that is both 2-automatic and p-automatic is ultimately
  periodic. Then f is p-automatic if and only if f is constant
  on the positive integers. The value f(0) is not restricted.
  [map: shortcut px+1 and px-1]
status: proved
tier: 0
depends_on: [L5052]
created: 2026-12-24T09:52:49Z
updated: 2026-12-24T23:49:29Z
---

# theory/models_computation/L14628_odd_base_automatic_invariants_are_constant

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/_proof|_proof]]: Following the parities of the offset turns a binary section into a
base-p section with an offset in range. A finite p-kernel then gives
a finite binary kernel, Cobham's theorem gives a period, and L5052
removes it.

[[theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/evidence/_index|evidence/]]: Complete enumeration of the binary offsets through level 10 for six
multipliers and both signs, the periodic invariant of offset 5, and
364 pairwise different ternary sections of one basin of 3x-1.

***

**For $px+1$ and $px-1$ with $p$ odd, a function that is constant
along orbits and has a finite base-$p$ kernel is constant on the
positive integers.**

## Statement

Let $p\ge3$ be an odd integer and $c\in\{1,-1\}$. On the integers
$x\ge0$ put $T(x)=x/2$ for even $x$ and $T(x)=(px+c)/2$ for odd
$x$. Let $f$ be a function from the integers $n\ge0$ to any set
with $f(T(n))=f(n)$ for every $n\ge1$. Such an $f$ is called an
*invariant* below. For an integer $b\ge2$ let
$$
 \mathcal K_b(f)=\{\,n\mapsto f(b^en+r):\ e\ge0,\ 0\le r<b^e\,\}
$$
be its $b$-kernel, and call $f$ *$b$-automatic* if
$\mathcal K_b(f)$ is finite.

* **(a)** $\mathcal K_2(f)\subseteq\mathcal K_p(f)$. More exactly,
  let $a\ge0$ and $0\le s<2^a$, let $k$ be the number of odd terms
  among $T^i(s)$, $0\le i<a$, and let $r=T^a(s)$. Then
  $0\le r<p^k$ and $f(2^an+s)=f(p^kn+r)$ for every $n\ge0$.
* **(b)** Assume Cobham's theorem for the bases $2$ and $p$: a
  sequence that is both $2$-automatic and $p$-automatic is
  ultimately periodic. Then $f$ is $p$-automatic if and only if
  $f$ is constant on the positive integers.

The value $f(0)$ is not restricted. The multiplier $p$ need not be
prime.

## What it says

A set of starts that is closed under $T$ and under $T^{-1}$ has an
invariant indicator. By (b) no finite automaton that reads the
base-$p$ digits of $n$ decides membership in such a set, unless the
set or its complement in the positive integers is empty. Clause (a)
is the reason that one base is enough. The first $a$ steps of the
orbit turn the $2^a$ classes modulo $2^a$ into classes modulo powers
of $p$, so a finite base-$p$ kernel forces a finite binary kernel,
and Cobham's theorem applies to the two bases together.

The statement has content on both sides. For $3x-1$ the starts that
enter the cycle $5\to7\to10\to5$ form a nonempty invariant set that
misses $1$, so by (b) the ternary kernel of its indicator is
infinite. The offsets $\pm1$ matter. For $T(x)=(3x+5)/2$ at odd $x$
the indicator of the multiples of $5$ is an invariant, it is not
constant, and it is automatic in every base.

## What it does not give

It proves no kernel finite, so it decides neither the conjecture nor
one of its two weak forms. It holds for $3x+1$ and $3x-1$ alike,
although $3x-1$ has several cycles, and so it cannot separate the two
maps. It gives no lower bound for the number of base-$p$ sections of
a given level.

## What was on file and what is new

[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|L974 computes the binary kernel of a 3x+1 invariant from its unit ternary sections]],
and
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/basin_kernel|the basin-kernel page draws from it, with Cobham's theorem, that a finite binary kernel is equivalent to constancy for 3x+1]].
[[research/basin_section_rigidity/section_span|The section-span page normalizes the sections of a 3x+1 invariant in the two bases together to ternary ones]],
which contains (a) for $p=3$, $c=1$.
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559(c) uses the same reduction and shows, under the finite-place rational Subspace Theorem, that the ternary sections of a nonconstant 3x+1 invariant are pairwise different]].
That is stronger than an infinite ternary kernel, for this map and
under that hypothesis.

For $3x+1$ constancy is on file in every base. The case $M=0$ of
`automatic_relations_invariant` in
`paper/parts/p06_certificates/automatic_relations.tex` says that a set
of positive integers that is automatic in some base $b\ge2$ and
invariant under $T$ is empty or full. Its proof uses orbit visits
and does not use Cobham's theorem. An automatic $f$ has finitely many
values and automatic level sets, so (b) for $3x+1$ follows.
The paper credits
[a preprint of u/fourier_wren, version 3, Theorem 8 and Section 7](https://rstation.ai/problems/collatz/papers/64/v3),
with the bases $2^i3^j$ for both signs of $3x\pm1$. That preprint was
not read for this card. By that
credit (b) for $3x-1$ is not new.

New here are (a) for $p\ge5$ with both signs and for $p=3$, $c=-1$,
and (b) for $p\ge5$. For $p=3$ clause (b) has another proof here, from
Cobham's theorem and without the Subspace Theorem.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library cards and the paper's parts were searched
for Cobham, Mahler, "automatic set", "automatic sequence",
"-automatic", "finite kernel", "binary kernel", "ternary kernel",
"affine section", "constant along orbits", `px+c`, `px-1`, `f(3^`,
`f(p^k`, `2^a n+s` and `3^j n+s`. This is a comparison with the
corpus. No outside literature search was made.

## Standing

Proved, author-recorded, tier 0. No independent verification record
is filed. The statement and its argument come from a working text
written by Claude Opus. A second reader, a separate fresh-context
session of Claude Opus charged to refute that text, reported that both
clauses hold. The card's author, a separate session of Claude Opus that
took no part in the working text or its check, derived the proof for
this card and wrote the evidence program.
A further separate fresh-context session of Claude Opus rederived each
step of the proof here and ran the evidence before the card was filed.
That reading is not a review under the verification rules and confers
no tier. Each of these roles was taken by Claude Opus (versions 5.5
and 5.6). Every reader is a language model in its own context, and none is
a human reader. The author and the readers are one model family in
separate contexts.

**Dependency roles.**
[[theory/models_computation/L5052_periodic_affine_invariant_conductor/_index|L5052 (tier 0) turns an ultimately periodic invariant into one that is constant on the positive integers]],
used at multiplier $p$ and offset $c=\pm1$ in the last step of (b).
Cobham's theorem is used once in (b), for the bases $2$ and $p$ and
for $f$ itself. The form used is Theorem 11.2.2 of
[[../library/allouche_shallit_2003_automatic_sequences/_index|Allouche and Shallit (2003), whose Theorem 6.6.2 identifies finite kernels with finite automata]].
Both statements were read for this card in the edition that the
library card names, and their proofs were not checked. The library's
read status for that source does not cover them.
[[../library/bruyere_hansel_michaux_villemaire_1994_logic_p_recognizable/_index|Bruyère, Hansel, Michaux and Villemaire (1994), Theorem 7.7 with Theorem 7.3, give the same input]].
Clause (a) uses no published theorem.

## How to verify

In the [proof](_proof.md) check the bound $0\le(ps+c)/2<pA/2$ in
Section 1, which uses $|c|=1$, and the passage from a finite kernel to
finitely many values in Section 2. Then compare the hypotheses of L5052
with the invariance used here. The
[[theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/evidence/_index|evidence program]]
tests (a) for six multipliers and both signs and runs the two controls
named above.

## Roadmap

The statement is complete.
[[theory/models_computation/L14629_binary_automatic_invariants_are_constant/_index|L14629 treats a finite binary kernel for primes p]],
and
[[theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/_index|L14630 carries both results to Mahler equations in one base]].
A finite kernel for an invariant set of $3x+1$ that misses $1$ would
show that the set is empty. No construction of one is known here.
