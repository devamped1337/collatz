---
name: theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/_proof
desc: |
  Strict visits to all the units in one octave overlap at
  most sixteen times. At a fixed first-visit date the trees
  of distinct sites are disjoint except on the cycle.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/_proof

[[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/_index|..]]

***

For [[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/_index|L16217]]
call any positive site prime to three a unit, including
even ones. Write $V=V(E)$ and $R=\#(V\cap(X/2,X])/X$.

## All larger scales

For each unit $y\in V\cap(Y/2,Y]$ there are $\gg X/y$
starts in $(X/2,X]$ visiting $y$ strictly. This is
`predecessor_density_bound`(b) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
Strictness means that $j>0$ steps before the visit the site is
greater than $2^{j/16}y$. All these starts belong to $V$.
If one start is counted at dates $t_1<t_2$ for the same
octave, then
$$
           Y\ge T^{t_1}x>2^{(t_2-t_1)/16}Y/2 .
$$
All the dates lie within a span strictly less than sixteen.
There are at most sixteen of them. Hence the number of units
in this octave is $O(RY)$. Sum over the octaves below $Y$ to
obtain the same bound for all units in $V$ through $Y$.

Multiples of three above $X/2$ through $Y$ cost at most
$RX\le2RY$ if there are any. For the rest write $x=2^i v$
with $v$ odd. No visit to $E$ has occurred before leaving the
multiples of three, so $Tv$ is a unit in $V$ at most
$\min(X,2^{1-i}Y)$. At fixed $i$ the map from $x$ to this
site is injective. Apply the unit bound and sum the geometric
series. This proves the first assertion.

For $E=\{z\}$ the density exists by the paper's landing law
applied to the mark $\mathbf1_{P(z)}$, whose only possible
defect is $z$. Letting $X$ grow proves the initial-fraction
comparison. Also $1/z\ll d(z)$.

## First visits at one date

At any fixed first-visit date the nonperiodic unit starts have
pairwise disjoint predecessor sets. Indeed if the path from one
reaches another before $z$, the latter has a smaller first-visit
date. If it does so after visiting $z$, the latter is periodic.
Thus $1/x\ll d(x)$ and finite additivity bound their reciprocal
sum by $O(d(z))$. At most one cyclic start has the prescribed
first date, and its density equals $d(z)$.

On the shortcut clock write a remaining start as $2^i v$
as above. Its image $Tv$ has first date $n-i-1$, is a unit,
and $1/x\le2^{1-i}/(Tv)$. Sum the unit bounds in $i$.
On the odd clock the disjointness argument still uses the
full shortcut predecessor sets, since visits between odd
sites are visits under $S$. Each nonunit odd start has unit
image $v$ with first date $n-1$. All of its parents together
cost at most $\sum_{g\ge1}6/(2^g v)=6/v$ in reciprocal weight.

## Lower bounds on the suprema

The supremum of fractions is at least their limit. For first
visits on the shortcut clock, let $\mathcal H_0$ be the fixed
points of the first tilted minimum label $\Lambda$ of
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
Its law on starts through $Y$ converges in total variation.
Fix a finite set of labels carrying probability greater than
$1-d(z)/4$. For each label in the set visiting $z$, the
first subsequent visit has a finite date. Let $C_z$ be the
largest such date, or zero if none occur. Any visitor with
one of the selected labels reaches $z$ by $16\log_2 x+C_z$,
since either the visit precedes landing or it follows from
that label. Thus a set of lower density at least $d(z)/2$
visits by this bound. By partial summation its reciprocal
weight through $Y$ is at least $(d(z)/3)\ln Y$ for large $Y$.
Some date through $16\log_2 Y+C_z$ therefore carries weight
$\gg d(z)$ with an absolute constant. Finally, for the odd
clock at odd $z$ the paper's first-visit mass tends to
$\kappa d(z)$ by `mass_visits` in
`paper/parts/p04_backward_tree/inverse_mass.tex`.
