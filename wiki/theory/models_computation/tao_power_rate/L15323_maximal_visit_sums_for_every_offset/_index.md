---
name: theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset
desc: |
  For the odd rule (3x+q)/2, q odd and prime to 3 of either
  sign, the starts whose orbit stays large and the maximal
  first visit sums obey the bounds of L15073 with the same
  saving 0.093689, negative starts included. The constants
  depend on q. Nothing separates 3x+1 from rules with cycles.
tags: []
sources: []
id: L15323
statement: |
  Let q be an odd integer prime to 3, of either sign, and
  T_q(x)=x/2 for even x, (3x+q)/2 for odd x on the integers.
  Take g=0.093689. For X,m>=1 the number of integers x with
  1<=|x|<=X and |T_q^i x|>=m for all i>=0 is <<_q X m^(-g).
  For a positive integer y let P(y) be the set of positive x
  with T_q^n x=y for some n>=0, t_y(x) the least such n,
  m_y=min P(y) and W(y)=sup_X #(P(y) intersect [1,X])/X
  +sup_n sum_(x in P(y):t_y(x)=n) 1/x. Then W(y)<<_q m_y^(-g),
  sum_(y in I) W(y)<<_q Y^(1-g) for every interval I of Y
  consecutive positive integers and sum_(y>=Y) W(y)/y<<_q Y^(-g).
  Also #{1<=y<=M: T_q^i y>=y for all i>=0}<<_q M^(1-g), so T_q
  has <<_q M^(1-g) cycles with a nonzero member in [-M,M].
  The constants are ineffective. Use L15322, hence L15072 with
  the finite-place rational Subspace Theorem and the integer
  checks of L14098, the residue estimate T1, and the argument
  of L15073. [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L15322, L15072, L15073]
created: 2026-12-25T23:18:13Z
updated: 2026-12-26T02:17:29Z
---

# theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_proof|_proof]]: Follow the proof of L15073 step by step for T_q. The image
count and the residue sum come from L15322; the other steps
change only by factors |q|, the predecessor class 2q mod 3
and the signs of orbits.

[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/evidence/_index|evidence/]]: Exact tests of the sign facts, the affine and product
identities, the odd predecessor class, record cells on small
targets and the cycles of T_(-1) and T_5 named on the card.

***

**The density and visit bounds of L15073 hold for every odd rule
$(3x+q)/2$ with $q$ prime to $3$, with the same exponent.**

## Statement

Let $q$ be an odd integer prime to $3$, of either sign. On the
integers put $T_q(x)=x/2$ for even $x$ and $T_q(x)=(3x+q)/2$ for
odd $x$, and let $g=0.093689$.

**(a) Orbits that stay large.** For $X,m\ge1$,
$$
 \#\{x\in\mathbb Z:1\le|x|\le X,\ |T_q^ix|\ge m
 \text{ for all }i\ge0\}\ll_q Xm^{-g}.
$$

**(b) Visits.** For a positive integer $y$ let $P(y)$ be the set
of positive integers $x$ with $T_q^nx=y$ for some $n\ge0$, let
$t_y(x)$ be the least such $n$, and put
$$
 m_y=\min P(y),\qquad
 W(y)=\sup_{X\ge1}\frac{\#(P(y)\cap[1,X])}X
      +\sup_{n\ge0}\sum_{x\in P(y):\,t_y(x)=n}\frac1x .
$$
For every interval $I$ of $Y$ consecutive positive integers,
$$
 W(y)\ll_q m_y^{-g},\qquad
 \sum_{y\in I}W(y)\ll_qY^{1-g},\qquad
 \sum_{y\ge Y}\frac{W(y)}y\ll_qY^{-g}.
$$
**(c) Starts that never fall below themselves.** For $M\ge1$,
$$
 \#\{1\le y\le M:\ T_q^iy\ge y\text{ for all }i\ge0\}\ll_qM^{1-g}.
$$
The least member of a cycle of positive integers is such a start.
Hence $T_q$ has $\ll_qM^{1-g}$ cycles with a nonzero member in
$[-M,M]$.

The constants depend on $q$ and are ineffective. The statement
holds relative to
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]],
hence to L15072 with the finite-place rational Subspace Theorem
and the integer checks of L14098, to the residue estimate T1,
and to the argument of
[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]].

## What it says

For $q>0$ the positive integers are invariant, and on positive
starts (a) reads $\#\{x\le X:\min_iT_q^ix\ge m\}\ll Xm^{-g}$. For
$q<0$ a positive orbit can turn negative, once, through a site of
absolute value below $|q|/2$, and then stays negative. So for
$m>|q|/2$ the condition in (a) on a positive start says that its
orbit stays positive with least site at least $m$. Negative
starts of $T_q$ are positive starts of $T_{-q}$ with the signs
reversed. At $q=1$, clause (a) adds the negative integers to the
first bound of L15073, although $T$ has the cycles through $-1$,
$-5$ and $-17$ there. Clause (b) is the visit bound of L15073 for
positive targets and positive visitors. Clause (c) counts the
starts that could be the least site of a cycle or of an orbit
that never returns below its start: there are at most
$O_q(M^{0.906311})$ of them up to $M$, for every $q$.

These counts do not distinguish $3x+1$ from $3x-1$ or $3x+5$.
They hold with the same exponent for $T_{-1}$, which has the
cycles $\{1\}$, $\{5,7,10\}$ and one of length $11$ through $17$,
and for $T_5$, which has the cycles $\{1,4,2\}$,
$\{19,31,49,76,38\}$ and $\{23,37,58,29,46\}$, among others. An
argument that uses only counts of this kind, and so applies to
every $T_q$ alike, therefore cannot show that every positive
orbit of $T$ reaches $1$. This is an observation about such
arguments, not a theorem; `docs/approach_vetting.md`, under
"Twin transport", states the general test.

## What it does not give

The dependence of the constants on $q$ is not stated here;
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324]]
makes it explicit for (a), (c) and the first bound of (b), and
[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326]]
gives bounds with no factor of $q$ above the height $c|q|$, at
exponents below $0.05004$. No constant is effective. Clause
(b) omits negative targets and visitors of the other sign. The
bounds say nothing about a single orbit: they exclude no
divergent orbit and no further cycle of any $T_q$. The exponent
is that of L15073 and is not improved.

## What was on file and what is new

L15073 proves the four bounds for $T$ on the positive integers.
[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708 (a)(iii)]]
proves $E_d(X,B)\ll_dXB^{-781/10000}$ for $d\in\{-1,1,5\}$, a
smaller saving for three offsets.
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
proves directly, for $c\ge-1$, a weaker bound, tending to zero,
for the density of starts that miss a long initial interval. The
related-work section of the paper
(`paper/parts/front_matter/related_work.tex`) records a preprint
of Nashida that bounds, for the odd branch $3x+c$, the proportion
of starts whose minimum exceeds $M$ by a negative power of $M$.
No library card holds that preprint, its exponent and its range
of $c$ are not recorded in the corpus, and it was not read for
this card. For $T$,
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
with the exponent of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
bounds by $O_u(V^{1-(1-a)u})$, $a=0.906311$, for each fixed
$u<1$, the starts $x\le V$ with a long path that stays above
$x^u$. Clause (c) is the level $x$ itself, for every $T_q$. New
here are the saving $0.093689$ for every $q$ of either sign, the
negative starts in (a), the visit bounds (b) for $T_q$, and the
count (c) with its bound on the number of cycles.

**The search behind "new".** On 2026-12-25 the ledger, the
research and theory pages, the library Markdown and the paper
sources under `paper/parts` were searched for $T_q$, $T_c$,
$T_d$, 3x+q, 3x+c, 3x+d, 3x-1, 3x+5, every offset, all offsets,
all moduli, every odd c, every odd d, every odd q, signed offset,
generalized Collatz maps, Nashida, twin transport, cannot
distinguish, 0.093689, 0.0917, 906311, 0.0781 and B^(-781, and
for the claim numbers L15072, L15073, L14183, L14213, L13708,
L13770, L13744, L14043 and L15031. No search of the external
literature was made.

## Standing

Proved at tier 0 relative to its inputs. The card and the proof
were written by Claude Opus. No independent review is filed, and
no Lean declaration covers the claim. The proof redoes each step
of the proof of L15073 for $T_q$, so a gap in that proof would
reach this claim too. L15072 and L15073 are themselves at tier 0
without review, and L15072 rests on the finite-place rational
Subspace Theorem.

**Dependency roles.**
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]]
supplies the image bound for $T_q$ used in the finite test, and
the residue sum for $T_q$ used for the balance on record cells.
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
supplies the constants $k$ and $s$ through L15322; its
separation uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
(library status: claims checked) and the integer checks of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]]
supplies the argument: the finite test, the record cells, the
two cuts and the sums over targets. The walk estimate
`walk_averaging` (a) of the paper bounds the strip masses.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_proof|proof]],
whose opening paragraph lists the changes from L15073. Check the
signs of orbits for $q<0$, the class $2q$ modulo $3$ in the
recursion, and the factor $|q|$ in each cell width. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/evidence/_index|finite tests]]
check the identities, the cells on small targets and the cycles
named above. They do not test any asymptotic count.

## Roadmap

Proved relative to L15322, L15072, L15073 and T1; nothing
further is open here.
