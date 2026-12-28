---
name: theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset
desc: |
  Uniform bounds in the offset q control the numbers of orbits
  staying high and of cycles with a small member, and the visit
  sum at each target with m_y >= c|q|. Every saving below 1-s
  is allowed for the image exponent s of L15072, including
  0.093689. The constants are ineffective.
tags: []
sources: []
id: L15324
statement: |
  Let q be an odd integer prime to 3, of either sign, Q=|q|, and
  T_q(x)=x/2 for even x, (3x+q)/2 for odd x on the integers. Put
  g=0.093689 and let k, s<1-g be the constants of L15072, so
  that every interval of 2^L consecutive integers carries at
  most 2^(sL) pairs (T^(kL)x,J_(kL)(x)) for all large L. Let
  P(y), m_y, W(y) be as in L15323. For every real sigma with
  0<sigma<1-s there are C,c>=1, not depending on q, such that
  for every q: (a) for X,m>=1 the number of integers x with
  1<=|x|<=X and |T_q^i x|>=m for all i>=0 is
  <=C X (Q/m)^sigma; (b) W(y)<=C (Q/m_y)^sigma for every
  positive integer y with m_y>=cQ; (c) for M>=1,
  #{1<=y<=M: T_q^i y>=y for all i>=0}<=C M (Q/M)^sigma, and
  T_q has at most 2 C M (Q/M)^sigma cycles with a nonzero
  member in [-M,M]. Hence (d) sigma=g is allowed, and (e)
  for every A>1+g/(1-g-s) there are C,c with (a)<=C X m^(-g)
  for m>=Q^A, W(y)<=C m_y^(-g) for m_y>=max(cQ,Q^A), and
  the bounds in (c) are C M^(1-g) for the positive starts
  and 2 C M^(1-g) for the cycles when M>=Q^A.
  The constants are ineffective. Use
  L15322 (a), L15072 with the finite-place rational Subspace
  Theorem, and the record cell recursion of L15323 at q=1,
  hence T1.
  [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L15322, L15323, L15072]
created: 2026-12-26T00:16:00Z
updated: 2026-12-26T08:37:50Z
---

# theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_proof|_proof]]: Use the class translation twice. It moves the finite test to
intervals shorter by the factor |q|, at their own level, and
it turns each record cell of T_q into a record cell of T. A
height then enters only through its ratio to |q|, above
thresholds of the form c|q|.

[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/evidence/_index|evidence/]]: Exact tests of the transfer of a record cell of T_q to a
record cell of T and to a cell of positive starts, of the
finite test on each class modulo |q|, and of the growth bound
for starts that stay above themselves.

***

**The counts of high orbits and cycles admit bounds uniform in
the offset. The same holds for $W(y)$ at each target whose least
predecessor has size at least a fixed multiple of $|q|$.**

## Statement

Let $q$ be an odd integer prime to $3$, of either sign, and
$Q=|q|$. On the integers put $T_q(x)=x/2$ for even $x$ and
$T_q(x)=(3x+q)/2$ for odd $x$; $T=T_1$. Let $g=0.093689$. By
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
there are an integer $k\ge1$ and a real $s<1-g$ such that, for
all large $L$, every interval of $2^L$ consecutive integers
carries at most $2^{sL}$ pairs $(T^{kL}x,J_{kL}(x))$. Put
$\gamma=1-g-s>0$. For a positive integer $y$ let $P(y)$ be the
set of positive integers $x$ with $T_q^nx=y$ for some $n\ge0$,
$t_y(x)$ the least such $n$, $m_y=\min P(y)$ and
$$
 W(y)=\sup_{X\ge1}\frac{\#(P(y)\cap[1,X])}X
      +\sup_{n\ge0}\sum_{x\in P(y):\,t_y(x)=n}\frac1x ,
$$
as in
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]].

Fix a real $\sigma$ with $0<\sigma<1-s$. There are constants
$C\ge1$ and $c\ge1$, depending on $\sigma$ and not on $q$, such
that the following hold for every $q$.

**(a) Orbits that stay large.** For $X,m\ge1$,
$$
 \#\{x\in\mathbb Z:1\le|x|\le X,\ |T_q^ix|\ge m
 \text{ for all }i\ge0\}\le C\,X\,(Q/m)^\sigma .
$$

**(b) Visits.** For every positive integer $y$ with $m_y\ge cQ$,
$$
 W(y)\le C\,(Q/m_y)^\sigma .
$$

**(c) Starts that never fall below themselves.** For $M\ge1$,
$$
 \#\{1\le y\le M:\ T_q^iy\ge y\text{ for all }i\ge0\}
 \le C\,M\,(Q/M)^\sigma ,
$$
and $T_q$ has at most $2CM(Q/M)^\sigma$ cycles with a nonzero
member in $[-M,M]$.

**(d) With the exponent $g$.** Since $g<1-s$, the value
$\sigma=g$ is allowed. So there are $C$ and $c$, not depending on
$q$, such that the count in (a) is at most $CX(Q/m)^g$ for all
$X,m\ge1$, that $W(y)\le C(Q/m_y)^g$ whenever $m_y\ge cQ$, and
that the count in (c) is at most $CM(Q/M)^g$ for all $M\ge1$,
with twice as much for the cycles.

**(e) With the exponent $g$ and no factor of $Q$.** For every
$A>1+g/\gamma$ there are $C_A$ and $c_A$, not depending on $q$,
such that the count in (a) is at most $C_AXm^{-g}$ whenever
$m\ge Q^A$, that $W(y)\le C_Am_y^{-g}$ whenever
$m_y\ge\max(c_AQ,Q^A)$, and that the count in (c) is at most
$C_AM^{1-g}$ whenever $M\ge Q^A$, with twice as much for the
cycles.

All constants are ineffective. The statement holds relative to
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]],
to L15072 with the finite-place rational Subspace Theorem and the
integer checks of L14098, to the residue estimate T1, and to the
proof of L15323.

## What it says

At $q=1$, clauses (a) and (c) and the first bound of clause (b)
of L15323 are recovered, with a saving $\sigma$ that may be taken
slightly above $g$. For general $q$ the bounds are those of the
case $q=1$ with every height divided by $Q$: the starts up to $X$
whose orbit never comes below $m$ have density at most
$C(Q/m)^\sigma$, and $T_q$ has at most $2CQ^\sigma M^{1-\sigma}$
cycles with a nonzero member in $[-M,M]$. This is the scaling of
the identity $T_q(qx)=q\,T(x)$, by which the multiples of $q$
carry a copy of $T$ at the heights $m/Q$. The bounds here concern
the total over all classes modulo $Q$.

The reason is the image count. An interval of $2^L$ integers
splits into $Q$ classes, each of which behaves like an interval
of $2^L/Q$ integers under $T$, and the finite test is run on each
class at the level of that shorter interval (Lemma 2.1 of the
proof). The thresholds $m_y\ge cQ$ come from the width of a
record cell and from the products $\prod(1+q/(3x_j))$, which are
controlled only above a constant times $Q$. Nothing else depends
on $q$. In particular the number of visitors of a target
$z\ge cQ$ that arrive at a record date is at most a constant
times $X/z$, with a constant that does not depend on $q$ (Lemma
3.4 of the proof).

Clause (d) is the case $\sigma=g$. Clause (e) removes the factor
of $Q$ at the price of a threshold $Q^A$ whose exponent depends
on the margin $\gamma$ of L15072.

The companion claim
[[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_index|L15325]]
shows from the other side that the unit $Q$ is necessary. For
$q=2^n-3^{\lfloor n/2\rfloor}$ a bound of the form (d) with $Q^A$
in place of $Q$ fails for every $A<1$, so the exponent $1$ of $Q$
in (d) is the least possible. The bound of (e) for the count in
(c) fails for every $A<1/(1-g)$, about $1.1034$.

## What it does not give

The constants are ineffective.
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]] (d)
uses an image exponent $s<0.905947$, so $\sigma=0.094053$ is
admissible in (a)–(c). For $g=0.093689$ this gives (e) with
$A=94053/364$, since $A(\sigma-g)=\sigma$. Whether the count
in (c) admits $A=1/(1-g)$ remains open. Clause (b) is pointwise
and requires $m_y\ge cQ$ even in (e). The two sums over targets of
L15323 (b) are not made uniform: they include targets with small
$m_y$, for which no bound on $W(y)$ that is uniform in $q$ is
proved here. Below the height $Q$ the bounds say nothing beyond
the trivial count, and at heights of the order of $Q$ they are a
constant times the trivial count.
[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326]]
bounds the same counts from the height $cQ$ on with no factor of
$Q$, for exponents below $0.05004$, and without L15072. The
bounds say nothing about a single orbit: they exclude no
divergent orbit and no cycle of any $T_q$. The proof here
uses the exponent of L15072.

## What was on file and what is new

L15323 proves (a), (b) and (c) for each $q$ with constants whose
dependence on $q$ it does not state, and lists as a limit that no
bound is uniform in $q$. L15322 proves the class translation and
the image bound $I_q(k,m)\le|q|\,I_1(k,m)$, with a threshold
$m_0(q)$ that grows with $\log|q|$.
[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]]
is the case $q=1$ on the positive integers.
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213]]
proves, for $X/(z+|c|)$ large, a lower bound of the order
$X/(z+|c|)$, uniform in the offset $c$, for the starts in
$(X/2,3X/4)$ that reach a target $z$ prime to six. Its scale
$z+|c|$ is the scale of the thresholds here: above $z\ge c|q|$,
Lemma 3.4 of the proof bounds the visitors that arrive at a
record date by a constant times $X/z$.
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
describes, uniformly in a positive odd denominator $q$, the law
of numerators at denominator $q$ after many odd returns; its
masses $2f(y/q)/q$ also have the scale $q$. It concerns
distributions and gives no count of orbits that stay large. New
here are the constants that do not depend on $q$, the dependence
on a height through its ratio to $|q|$ alone, the forms (d) and
(e), the finite test run on each class at its own level (Lemma
2.1 of the proof), and the injection of each positive record
cell of $T_q$ into a record cell of $T$ (Lemma 3.2 of the proof).
This removes the offset from the upper bound on cell mass.

**The search behind "new".** On 2026-12-26 the ledger, the
research and theory pages, the library Markdown and the paper
sources under `paper/parts` were searched for uniform in q,
uniformly in q, uniform in the offset, uniformly in c, uniformly
in d, independent of the offset, every offset, all offsets,
$T_q$, 3x+q and 3x+k, and for the claim numbers L15322, L15323,
L15072, L15073, L14213, L14183 and L13786. The pages found that
speak of uniformity in $q$, $c$ or $d$ use the letter for another
quantity, such as a denominator, a modulus or a frequency, apart
from L13786 and the limit stated on L15323. The ledger rows that
match were read; the page hits were not all read. No search of
the external literature was made.

## Standing

Proved at tier 0 relative to its inputs. The card and the proof
were written by Claude Fable. No independent review is filed, and
no Lean declaration covers the claim. The proof repeats the
steps of the proof of L15323 with explicit constants and uses
Lemma 3.3 of that proof at $q=1$, so a gap in that proof would
reach this claim too. L15322, L15323 and L15072 are themselves at
tier 0 without review, and L15072 rests on the finite-place
rational Subspace Theorem.

**Dependency roles.**
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]]
supplies the class translation, clause (a). It is used twice: to
run the finite test on each class modulo $|q|$, and to carry a
record cell of $T_q$ to a record cell of $T$.
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
supplies $k$, $s$ and the image bound for $T$ on every interval
of $2^L$ consecutive integers; its separation uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
(library status: claims checked) and the integer checks of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]]
supplies, through its proof, the sign facts, the affine and
product identities, the recursion for record cells at $q=1$, which
rests on the residue estimate T1, and the reductions of its
Sections 4 to 6. The walk estimate `walk_averaging` (a) of the
paper bounds the strip masses.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_proof|proof]],
whose opening list names the five places where the offset enters.
Check Lemma 2.1, where the image bound of L15072 is applied to
an interval shorter by the factor $|q|$ and the test is run at
the level of that interval; Lemma 3.2, where a cell
of $T_q$ is carried to a cell of $T$ and then to a cell of
positive starts; the thresholds $c_3|q|$ and $c_7|q|$; and the
arithmetic of exponents in Section 7. From the repository root
run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/evidence/_index|finite tests]]
check the transfer of cells and of the finite test and one growth
bound. They do not test any asymptotic count.

## Roadmap

Proved relative to L15322, L15323 and L15072. Two questions stay
open: whether the threshold in (e) for the count in (c) can be
lowered to $1/(1-g)$, and whether the sums over targets of
L15323 (b) hold with constants that do not depend on $q$.
[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326]]
answers the first question for exponents below
$1-H(1/\log_23)=0.05004\ldots$, where the threshold $1/(1-\eta)$
is exact; for the exponent $g$ it stays open.
