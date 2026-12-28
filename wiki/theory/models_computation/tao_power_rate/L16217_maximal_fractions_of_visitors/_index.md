---
name: theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors
desc: |
  Every initial fraction of visitors to a set of units
  persists up to an absolute factor. For one target the
  largest first-visit weight is comparable to its density.
tags: []
sources: []
id: L16217
statement: |
  For positive shortcut T and any set E of positive integers
  prime to 3 let V(E) be all starts visiting E, including at
  date zero. For 1<=Y<=X, #V(E) through Y divided by Y
  is at most an absolute constant times #V(E) in (X/2,X]
  divided by X. For one target z prime to 3 the supremum of
  the initial fractions and the supremum over dates of the
  reciprocal sums of first visitors are each comparable to
  the natural density d(z). When z is odd the same reciprocal
  comparison holds for odd starts under S(x)=odd part of 3x+1.
  [map: positive shortcut T and Syracuse S]
status: proved
tier: 0
depends_on:
- L14130
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/_proof|_proof]]: Strict visits to all the units in one octave overlap at
most sixteen times. At a fixed first-visit date the trees
of distinct sites are disjoint except on the cycle.

[[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/evidence/_index|evidence/]]: Check integer comparisons for the span of strict visits
and disjointness at a fixed date off cycles.

***

**A large initial fraction of visitors persists at every
larger scale.** The constant does not depend on the size of
the target set or on its least member.

## Statement

Use the shortcut $T$ on positive integers and the odd map
$S$ that takes the odd part of $3x+1$. Write $V(E)$ for
all positive starts visiting a member of $E$ under $T$,
including time zero. Whenever $3\nmid y$ for all $y\in E$,
$$
 \frac{\#(V(E)\cap[1,Y])}{Y}
    \ll\frac{\#(V(E)\cap(X/2,X])}{X},\qquad 1\le Y\le X .
$$
The implied constant is absolute, even for infinite $E$.
For positive $z$ prime to three write $P(z)=V(\{z\})$,
$d(z)$ for its natural density, and $t_z(x)$ for the first
visit date. Then
$$
 \sup_{Y\ge1}\frac{\#(P(z)\cap[1,Y])}{Y}
 \asymp d(z)\asymp\sup_{n\ge0}\sum_{x:t_z(x)=n}1/x.
$$
If $z$ is odd the last comparison holds also on the odd
starts with $t_z$ replaced by the first visit date under $S$.

## What it does not give

We do not assert existence of a density for every infinite
union. Targets divisible by three cannot be allowed without
qualification. The only visitors to three are $3\cdot2^j$
for $j\ge0$.

## What was on file and what is new

The lower bound $d(z)\gg1/z$ for individual unit targets
is in the paper and in the explicit estimates of
[[theory/g2_divergence/L16205_density_of_visits_to_odd_sites/_index|L16205]]
for odd $z$. Related counts appear in
[[theory/models_computation/tao_power_rate/L13812_first_visits_to_several_targets/_index|L13812]]
and the single-target estimates in
[[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_proof|the proof of L14193]].
The paper's result on minima bounds the two
suprema by a negative power of the least visitor. Here the
comparison uses the actual density. It applies in particular
to the common target of each class in Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/equation_17_1|interval problem]].

## Standing

Proved, tier 0. The inputs are the paper's strict counts
through a cutoff, its single-target density and odd first-visit
limits, and the label law of L14130.

## How to verify

The proof separates units from multiples of three and uses
first visits on both clocks. The
[[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/evidence/_index|overlap checks]]
test the strict count and the effect of repeated visits.
Two independent mathematical readers (GPT-6) derived the
comparisons on the two clocks and checked the scope of the proof.

## Roadmap

Apply the individual estimate to each entering edge in
[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_index|L16216]].
Different classes can have nested sets of unrestricted
visitors.
