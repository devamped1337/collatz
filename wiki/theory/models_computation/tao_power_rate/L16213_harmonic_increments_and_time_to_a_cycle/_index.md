---
name: theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle
desc: |
  A finite harmonic sum over the Syracuse law has increments
  equal to a decreasing sequence up to an absolutely summable
  error. Its growth measures both the time to a cycle and the
  mean loss on the cycles.
tags: []
sources: []
id: L16213
statement: |
  Use L16212. Write Q_m=sum_(y odd <=3^m) (u_m(y)-1/y),
  a_m=||A_1^m e_1||_1. Then Q_(m+1)-Q_m=a_m+r_m with
  sum |r_m| finite. The a_m decrease to kappa times the
  natural mean of the full product of b, positive iff some
  positive start escapes. A bounded subsequence from above
  exists iff Q_m has a finite limit iff all starts enter a cycle,
  only finitely many cycles exist, and sum_(z in H) t(z)/z
  is finite. H is the set of odd tilted heads prime to three
  in L14130. t(z) counts odd steps to cycle entry. Otherwise
  Q_m tends to positive infinity. [map: odd Syracuse S]
status: proved
tier: 0
depends_on:
- L14130
- L14133
- L14150
- L16212
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/_proof|_proof]]: A positive discounted mass decreases in total. Delaying
one such sequence by i terms costs at most twice i times
its initial mass. This controls all row delays together.

[[theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/evidence/_index|evidence/]]: Reconstruct the signed inputs by subtracting the low
parents. Compare the time sum with direct harmonic
sampling at each depth through five.

***

**Sublinear growth detects the absence of escape. Boundedness
also measures how long it takes to enter the cycles.**

## Statement

Use [[theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_index|L16212]]
with $\kappa=\ln(4/3)/2$. Thus $S$ is the next odd site,
$A_1$ transports along $S$ with discount $b(x)=3x/(3x+1)$,
$u_m=A_1^m(1/x)$, and $e_1$ is the discounted entrance at
the first tilted minimum. Put
$$
 Q_m=\sum_{y\le3^m,\ y\ {\rm odd}}(u_m(y)-1/y),\qquad
 a_m=\|A_1^m e_1\|_1,\qquad
 D(x)=\prod_{i\ge0} b(S^i x).
$$
For even $x$ evaluate $D$ at its odd part. Then
$$
 Q_{m+1}-Q_m=a_m+r_m,\qquad \sum_{m\ge0}|r_m|<\infty,\qquad
 a_m\downarrow E=\kappa d(D).
$$
Here $d$ takes the natural mean among positive starts.
For the natural density $\delta_e$ of escaping starts,
$$
            e^{-0.165}\kappa\delta_e\le E\le\kappa\delta_e .
$$
The upper bound is strict if there is escape. Both $Q_m/m$
and $Q_{m+1}-Q_m$ tend to $E$. Thus $Q_m=o(m)$ if and only
if every start eventually enters a cycle.

Let $\mathcal H$ denote the odd fixed points of the tilted
label that are prime to three. Write $t(z)$ for the number of
odd steps to the first cyclic site, zero there and infinite
on escape. For each cyclic component $C$ with odd period $k_C$
let $\rho_C$ be its natural density and
$r_C=k_C^{-1}\sum_{x\ {\rm on\ the\ odd\ cycle}}-\ln b(x)$.
Uniformly in $m\ge1$,
$$
 1+\max(Q_m,0)\asymp
 1+\sum_{z\in\mathcal H}\frac{\min(m,t(z))}{z}
   +\sum_{C\ {\rm cyclic}}\rho_C\min(m,1/r_C).
$$
The following conditions are equivalent.

1. $Q_m$ is bounded above on an unbounded sequence of indices.
2. $Q_m$ has a finite limit.
3. Every start enters a cycle, only finitely many cycles exist,
   and $\sum_{z\in\mathcal H} t(z)/z<\infty$.

Otherwise $Q_m\to+\infty$. Under these conditions the time to
cycle entry, in odd steps or shortcut steps, is $o(x)$ as
the starting integer $x$ tends to infinity.

## What it says

The row $R_m(y)=yu_m(y)$ is the density of the random Syracuse
offset modulo $3^m$ relative to the uniform law. The statistic
$Q_m$ samples that row on the odd representatives through $3^m$.
A finite sum on one period can therefore detect escape through
its asymptotic slope. Boundedness is a different test.

## What it does not give

No bound on $Q_m$ is asserted beyond the displayed estimates.
The finite-limit criterion allows more than one cycle. Nor do
we infer the moment condition from convergence of every orbit
to one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]]
and [[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/_index|L14723]]
give harmonic identities for the infinite periodic sum.
Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/section_15_2|Section 15.2]]
relates bounded sampling to the sum of discounted returns to
his selected sites. He attributes the slope test on p. 80 to
a prior calculation. Here the error on individual increments
is absolutely summable, and comparison with the tilted label
gives the two terms for entry and cyclic residence.

## Standing

Proved, tier 0. The proof derives the increment estimate,
the uniform comparison, and the criterion. Independent
mathematical readers (GPT-6) checked the source and the
argument with tilted minima. No formal proof is claimed.

**Dependency roles.** L16212 supplies the periodic estimates,
the discounted law, and its natural mean. The law of the label
and its mass bounds are from L14130. The positive lower bound
for component densities is
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]].
The explicit loss constant uses the paper's computed product
bound. Without that computation, L14150 gives an absolute
positive lower factor.

## How to verify

Check the start date for each row difference and the effect
of moving that date to zero. Then compare complete and partial
laps separately. The
[[theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/evidence/_index|finite checks]]
compare the two formulas for $Q_m$.

## Roadmap

Showing $E=0$ would exclude escape. The remaining cycle
question is independent of that vanishing in this argument.
