---
name: theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three
desc: |
  Under the Subspace Theorem the generating series of a
  nonconstant real invariant of the shortcut map satisfies no
  linear Mahler equation in base two and none in base three.
  Infinitely many values are allowed. Equations that mix the two
  bases are not covered.
tags: []
sources: []
id: L14653
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  T(2x)=x, T(2x+1)=3x+2 on the positive integers. Let f be a
  real function on the positive integers, bounded or not, that
  is not constant and has f(Tx)=f(x) for all x. Let b_0 be
  real and let B(z) be the formal power series
  b_0+sum_(n>=1) f(n) z^n. Let q be 2 or 3 and let r>=0 be an
  integer. If real polynomials P_0,...,P_r and R satisfy
  P_0(z)B(z)+P_1(z)B(z^q)+...+P_r(z)B(z^(q^r))=R(z), then all
  of P_0,...,P_r and R are 0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13901, L14562]
created: 2026-12-24T10:30:20Z
updated: 2026-12-24T10:30:44Z
---

# theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/_proof|_proof]]: Compare coefficients along a residue class. In base three each
monomial gives its own affine map. In base two the map of top
degree with offset -1 modulo the slope receives one coefficient,
and an induction on the order removes all polynomials.

[[theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/evidence/_index|evidence/]]: The linear system behind the proof has only the zero solution
for eight pairs of base and order with degree at most 20. On
the control map 3x-1 the coefficient columns of three equations
are independent. No instance of the theorem itself is known.

***

**The generating series of a nonconstant invariant function
satisfies no linear Mahler equation in base two, and none in base
three.**

## Statement

Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
On the positive integers let $T(2x)=x$, $T(2x+1)=3x+2$. Let $f$ be a
real function on the positive integers, bounded or not, that is not
constant and satisfies $f(Tx)=f(x)$ for every $x$. Let $b_0$ be real
and let $B(z)=b_0+\sum_{n\ge1}f(n)z^n$, as a formal power series. Let
$q\in\{2,3\}$ and let $r\ge0$ be an integer. If real polynomials
$P_0,\ldots,P_r$ and $R$ satisfy
$$
 \sum_{i=0}^rP_i(z)\,B\bigl(z^{q^i}\bigr)=R(z),                  \tag{1}
$$
then $P_0,\ldots,P_r$ and $R$ are all $0$.

## What it says

An equation (1) is a linear recurrence between the values of $f$ at
$m,\ m/q,\ m/q^2,\ldots$ and at bounded shifts of these arguments.
Read along a residue class of $m$ modulo $q^r$, it is a linear
relation among finitely many sections of $f$. Distinct sections are
independent by
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]],
so the relation is empty.

In the [[research/basin_section_rigidity/_index|section route]] the
finite dimension of the span of all sections would supply one equation
in base two and one in base three for the same series. Two such
equations make the series rational by a published theorem. The claim
shows that a single equation in either base is already impossible for
a nonconstant invariant. For the route this is an obstruction and not
progress: no equation of this kind can be found short of a proof that
the function is constant.

## What it does not give

It does not show that a nonconstant invariant exists. It says nothing
about an equation that contains powers $z^{2^i}$ and $z^{3^j}$
together. One mixed equation holds for every invariant:
the coefficient equation of the
[[research/basin_section_rigidity/section_span|section-span page]]
relates $B(z^3)$ and $B(z^6)$ to $B$ at the three products of $z^2$
with a cube root of unity. The claim does not treat bases other than two and three
or nonlinear equations. Linear differential equations are the subject of
[[theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark/_index|L14565]].

## What was on file and what is new

The independence that the proof uses is on file. Under the Subspace
Theorem
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
proves that the constant and all sections $f(3^an+I)$ of a nonconstant
real invariant are linearly independent over $\mathbb R(n)$, and the
manuscript has it as the corollary **Identities between affine
sections**, `pair_linear_independence` in
`paper/parts/p02_two_starts/several_tracks.tex`. Under the same theorem
[[theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark/_index|L14565]]
shows that the series of a mark satisfies a linear differential
equation with polynomial coefficients only if the mark is eventually
constant. Neither claim treats an equation between $B(z)$ and the
series $B(z^{q^i})$. The passage from a binary section to a section at
a map of slope a power of three, which Section 3 of the proof makes
for any integer offset, is on file for offsets between zero and the
slope:
[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|L974]]
and L14559 (c).

The case $r=0$ of the claim says that the series of $f$ is not
rational. For a function with finitely many values this is on file with
no hypothesis, as the corollary on the card of
[[theory/models_computation/L5052_periodic_affine_invariant_conductor/_index|L5052]].

For a function $f$ with finitely many rational values and equations
with $P_0P_r\ne0$ and algebraic coefficients the conclusion follows
from L14559 (c) and a published theorem of Adamczewski, Bell and
Smertnig on homogeneous equations:
[[../library/adamczewski_bell_smertnig_2023_height_gap/theorems_1_1_1_2|a Mahler series in base $q$ whose coefficients take finitely many values is $q$-automatic]].
Automatic means that the functions $n\mapsto f(q^en+t)$ with
$0\le t<q^e$ are finitely many. By L14559 (c) they are infinitely
many. If $R\ne0$, multiply (1) by $R(z^q)$ and subtract $R(z)$ times
the equation (1) at $z^q$. The result is homogeneous of order $r+1$,
and its first and last coefficients are not zero. The library holds
that theorem with its statement checked and its proof not verified.

The [[research/basin_section_rigidity/section_span|section-span page]]
uses the theorem of Adamczewski and Bell for a series with equations in
both bases. Here one equation suffices, under the Subspace Theorem.

For the indicator of the starts that reach 1, a published theorem of
[[../library/bell_lagarias_2014_genfun_natural_boundaries/inverse_orbit_natural_boundary_interface|Bell and Lagarias gives the unit circle as a natural boundary of the series if the indicator is not constant]].
The library holds it with its statement checked and its proof not
verified. It does not say whether the series satisfies a Mahler
equation.

New here is the step from the independence of L14562 to Mahler
equations: an equation in base three gives each monomial its own
affine map, and in base two one map receives a single coefficient. The
conclusion covers functions with infinitely many values, and its proof
does not use the theorem of Adamczewski, Bell and Smertnig.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library's cards and the manuscript's parts were
searched for Mahler equation, Mahler function, Mahler series,
automatic sequence, regular sequence, D-finite, holonomic, differential
equation, generating series and natural boundary near invariant
functions of the map, and for the hypothesis $f(Tx)=f(x)$. The search
found the pages named above and no statement on Mahler equations for
the series of an invariant. No search of the literature outside the
repository was made.

## Standing

Author-recorded, tier 0, conditional on the Subspace Theorem. No
independent verification record is filed.

The statement and its argument come from a working text on the linear
independence of sections, written by Claude Fable 5.2. A second reader,
a separate session of Claude Opus with a fresh context that was charged
to refute the text, checked them. The card's author, a further separate
session of Claude Opus that took no part in the working text or in its
check, derived every step of Sections 1 to 4 of the proof page. Before
the card was filed, one more separate session of Claude Opus with a
fresh context derived each of these steps again and ran the evidence
program. The model in these sessions is Claude Opus (versions 5.5 and
5.6). Every one of these readers is a language model in a context of
its own, and none is a human reader. The reader of the working text is
a different model from its writer. The card's author and the reader of
the proof page are one model family in separate contexts. None of these
readings is a review under the verification rules, and none confers a
tier.

The independence of sections that the proof takes as its input is the
statement of L14562. It is used as stated, and its proof was not
derived for this card. The paragraph **Input** of the proof page,
which takes it from there, was not part of the readings above. The
evidence program checks the cancellation argument for small orders and
degrees and tests the transported statement on the map $3x-1$.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
(tier 0) supplies the linear independence, modulo functions that vanish
for all large arguments, of the sections of $f$ at distinct maps
$x\mapsto3^ax+I$ with any integers $I$. Only real constant
coefficients are needed.
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
(tier 0) supplies that every component has positive natural density.
For a bounded $f$ this makes the variance of L14562 positive. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
enters only through L14562. The library holds that theorem with its
statement checked.

## How to verify

In the [proof](_proof.md) check, for $q=3$, that different monomials
give different maps, and for $q=2$ that the map of top degree at step
$i$ of the induction receives one coefficient only. Then run the
[[theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/evidence/_index|evidence program]].

## Roadmap

Decide which linear equations that mix the two bases hold for every
invariant. The one on the section-span page is equivalent to the
invariance itself.
