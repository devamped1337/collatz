---
name: theory/g2_divergence/L16205_density_of_visits_to_odd_sites
desc: |
  Overlapping inverse counts give a density lower bound for visits
  to each fixed positive odd site coprime to three. A separate
  estimate bounds the limiting escape mass above a certified
  floor. Sparse changes preserve density existence for invariant sets.
tags: []
sources: []
id: L16205
statement: |
  Use T(2x)=x,T(2x+1)=3x+2 on positive integers and binary log.
  Let V_z be the starts visiting z at any date >=0, d natural density,
  rho the density of starts tending to infinity. For each positive
  integer z, d(V_z) exists. For positive odd z prime to three there
  is a nonperiodic positive odd t visiting z with 512t<2^2920000000 z
  and d(V_z)>=d(V_t)>1/(512t)>2^(-2920000000)/z. In particular
  rho<=1-d(V_1)<1-2^(-2920000000), with equality in the first
  inequality iff there is no other cycle.
  Let A=2^24, D_i(x)=(1-2^(-14))i-(log 3) times the number of odd
  sites among the first i departures from x. For x>A choose the site
  y at the maximum D_i through first entrance into [1,A] inclusive
  or over all i>=0 in its absence. Its limiting mass pi(y) under
  uniform sampling through X is <=2^56/y. Suppose all starts through
  F>=A have bounded T orbits. Write J=floor(log F), B(j)=min(1,4096
  j^(-3/2)). Count N_j integers y>F in [2^j,2^(j+1)) with D_i(y)<=0
  for all 1<=i<=j, optionally removing any certified bounded sites.
  For each integer K>=J,
  rho<=2^56(sum_{J<=j<K} 2^(-j) N_j +64 B(K) 2^(-K/20))
  <=2^63 B(J) F^(-1/20).
  For any deterministic map U on positive integers differing from T
  at O(Y^nu) sites through Y for fixed 0<=nu<1, each set with
  x in B iff Ux in B has natural and logarithmic densities that agree.
  Orbit minima are tight under uniform sampling through X, so for
  every f(x) tending to infinity the starts with minimum above f(x)
  have density zero. If a strictly increasing U orbit from a positive odd z coprime to 3
  contains every edited site, the U escape density exceeds
  2^(-2920000000)/z.
  [map: shortcut T and specified deterministic changes]
status: proved
tier: 0
depends_on:
- L16203
- L16204
created: 2026-12-27T11:52:30Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16205_density_of_visits_to_odd_sites

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16205_density_of_visits_to_odd_sites/_proof|_proof]]: Bound the density of visitors using overlapping inverse word counts
and an entropy argument for reaching marked residues. Control the mass
of a limiting record site and sum a ballot estimate over possible
escaping labels. Treat sparse edits by stopping before the first
changed departure.

[[theory/g2_divergence/L16205_density_of_visits_to_odd_sites/evidence/_index|evidence/]]: Check inverse counts, overlapping cuts, routing and the unit flow.

***

**Every fixed positive odd site coprime to three has a positive
density of visitors, with an explicit lower bound. A separate
estimate uses the entire parity prefix of each possible escape
label above a certified floor.**

## Statement

Let $T(2x)=x,T(2x+1)=3x+2$ on positive integers. Write $d$ for
natural density, $V_z=\{x:T^i x=z\text{ for some }i\ge0\}$ and
$\rho=d(\{x:T^i x\to\infty\})$. Use binary logarithms.

**(a) Visits.** For every positive integer $z$, $d(V_z)$ exists.
For each positive odd $z$ coprime to three there is a nonperiodic
positive odd $t\in V_z$ with $512t<2^{2920000000}z$ and
$$
 d(V_z)\ge d(V_t)>\frac1{512t}>\frac{2^{-2920000000}}z.
$$
The same lower bound applies to the component of $z$, consisting
of starts meeting its trajectory at possibly unequal dates. Thus
$$
 \rho\le1-d(V_1)<1-2^{-2920000000}.
$$
Equality in the first inequality holds exactly when the cycle
through one is the only positive cycle.

**(b) Escape above a floor.** Set $A=2^{24}$ and
$$
 D_i(x)=(1-2^{-14})i-(\log 3)
 \#\{0\le a<i:T^a x\text{ odd}\}.
$$
For $x>A$ record the site at the maximum of $D_i(x)$ from date
zero through first entrance into $[1,A]$ inclusive, or forever if
there is no entrance. The limiting probability $\pi(y)$ of site
$y$ for uniform starts $A<x\le X$ satisfies
$\pi(y)\le2^{56}/y$.

Suppose every positive start through $F\ge A$ has bounded orbit.
Write $J=\lfloor\log F\rfloor$ and $B(j)=\min(1,4096j^{-3/2})$.
Let $N_j$ count integers $y>F$ in $[2^j,2^{j+1})$ satisfying
$D_i(y)\le0$ for all $1\le i\le j$, optionally deleting any
certified bounded sites. For every integer $K\ge J$,
$$
 \rho\le 2^{56}\left(\sum_{j=J}^{K-1}2^{-j}N_j+
 64B(K)2^{-K/20}\right)\le 2^{63}B(J)F^{-1/20}.
$$

**(c) Sparse changes.** Let $U$ map positive integers to positive
integers with $\#\{x\le Y:Ux\ne Tx\}=O(Y^\nu)$ for some fixed
$0\le\nu<1$. Every set satisfying $x\in B\iff Ux\in B$ for all
$x$ has equal natural and logarithmic densities. The orbit minimum
$M_U(x)=\min_{i\ge0}U^i x$ is tight under uniform sampling through
$X$. In particular, for every $f(x)\to\infty$,
$$
 d(\{x:M_U(x)>f(x)\})=0.
$$
This holds also in relative density inside any set of positive
density. If the strictly increasing $U$ orbit from a positive odd
$z$ coprime to three contains every changed site, the escape density
for $U$ exceeds $2^{-2920000000}/z$.

## What it says

A nonperiodic target permits adding the inverse counts across
different lengths. A second visit would make that target periodic.
For (c), every ordinary visitor to $z$ either reaches $z$ before a
changed departure or first encounters a change on the growing
orbit. In either case the edited trajectory escapes. Such examples
allow a positive escape density together with tight minima.

## What it does not give

Part (a) imposes no time, starting interval or first-entrance
condition. Part (b) bounds limiting mass. Its last expression
exceeds one at $F=2^{30}-1$. The estimate uses boundedness for
the positive shortcut, so a floor for the reflected map does not
suffice. Part (c) gives no strict gap between the densities of
two nested escape sets.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|L14719]]
already gives visitor density existence and applies to invariant
labels with sparse defects. Here a stopped record proves the edit
assertion directly.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
and
[[theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/_index|L15589]]
give quantitative first visits with additional restrictions. The
argument here pays for four preceding cuts in the inverse counts
and changes the schedule for reaching a marked residue. It gives
a smaller exponent for unrestricted visits than those two bounds.
The earlier descent clock notes give a floor factor $2^{164}$.
A separate estimate on limiting mass yields $2^{63}$ in (b).

## Standing

Proved, tier 0. The [proof](_proof.md) develops the overlapping
inverse counts and record estimates from the notes on the descent
clock. The appendices derive the binary cancellation and routing
estimates used here, building on L13795 and *Binary cancellation
in the Collatz inverse tree*. A GPT-6.3 Astra reader independent of
the source and card writers examined the source argument and
verifier logic, taking the finite cut bounds, prefix checks,
translation cover, routing schedule and flow comparisons as inputs.
No formal verification is claimed.

**Dependency roles.**
[[theory/g2_divergence/L16203_visibility_of_reflected_phases/_index|L16203]]
supplies parity coding, affine composition and the edited examples.
[[theory/g2_divergence/L16204_frequency_gaps_and_observation_times/_index|L16204]]
supplies the record partition, uniform record counts, site law
and positivity of nonempty invariant sets.

## How to verify

Check distinctness across lengths, the costs of the overlapping
cuts and the passage from a limiting record mass to the floor sum.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16205_density_of_visits_to_odd_sites/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover the prefix guard,
overlap estimates, entropy gains, routing, unit flow and initial
inverse gaps. They do not establish a new floor for the positive
shortcut.

## Roadmap

Excluding every extra cycle in
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
would identify $1-\rho$ with $d(V_1)$. Excluding escape in
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
still requires $\rho=0$. The visitor estimate alone gives neither.
