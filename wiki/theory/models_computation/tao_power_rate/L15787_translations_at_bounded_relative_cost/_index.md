---
name: theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost
desc: |
  Count translations in a unit interval of logarithmic height
  at each fixed normalized cost above the minimum. Prescribing
  the reduced denominator changes the rate. The boundary
  cost is excluded.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, finite-place rational Subspace Theorem on p. 741"
id: L15787
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, two and three. Use binary logs and T(2u)=u,
  T(2u+1)=3u+2 on Z_2.
  For Haar U and J_j counting odd departures before j set
  F(r)=lim_j E|J_j(U+r)-J_j(U)|. For nonzero r=z/3^b
  in Z[1/3] in lowest terms, b>=0, put
  H(r)=max(log |z|,theta b), theta=log 3, gamma=1-theta/2.
  Take Z with density exp(-z^2)/sqrt(pi), psi(y)=max(-2y,
  theta y/gamma), h_t(x)=E sqrt((t+psi(Z-x))/pi) and
  m(t)=min_x h_t(x) for t>=0 and real x.
  For integers n tending to infinity put W_n=sqrt(n/2).
  For fixed c>m(0), the log count of r with n<=H(r)<n+1
  and F(r)<=c sqrt(W_n), divided by W_n, tends to the
  unique t>0 with m(t)=c. If restricted to b=b_n for
  nonnegative integers b_n=n/2+x W_n+o(W_n) with fixed
  real x, the same holds for fixed c>h_0(x) with the
  unique t>0 solving h_t(x)=c. Both rates also hold
  counting only positive r. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15406, L15785, L15786]
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/_proof|_proof]]: Count possible numerators by the lengths of disjoint
intervals at one count value. Separate a remainder
before using the volume bound on it.

[[theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/evidence/_index|evidence/]]: Compare two greedy orders with all bases in the plane.
Check the translation remaining after a fixed prefix,
then count the exact gap distributions on lifted words.

***

**At each fixed cost above the minimum, the logarithm of
the number of shifts grows like a constant times the square
root of their binary height.** Inverting a Gaussian average
gives the constant.

## Statement

Assume the finite-place rational Subspace Theorem at
infinity, two and three. Use binary logs, $\theta=\log 3$,
$\gamma=1-\theta/2$. On the 2-adic integers let $T(2u)=u$,
$T(2u+1)=3u+2$ and let $J_j$ count odd departures before
date $j$. For Haar $U$ put
$$
 F_j(r)=\mathbb E|J_j(U+r)-J_j(U)|,\qquad
 F(r)=\lim_{j\to\infty}F_j(r).
$$
For nonzero $r=z/3^b\in\mathbb Z[1/3]$ in lowest terms with
$b\ge0$, set $H(r)=\max(\log|z|,\theta b)$. Let $Z$ have
density $e^{-z^2}/\sqrt\pi$ on the real line. Define
$$
 \psi(y)=\max(-2y,\theta y/\gamma),\qquad
 h_t(x)=\mathbb E\sqrt{(t+\psi(Z-x))/\pi},\qquad
 m(t)=\min_{x\in\mathbb R}h_t(x)
$$
for $t\ge0$. For integers $n\to\infty$ put $W_n=\sqrt{n/2}$,
$$
 A_n(c)=\{r:n\le H(r)<n+1,\ F(r)\le c\sqrt{W_n}\}.
$$
For every fixed $c>m(0)$,
$$
 \frac{\log\# A_n(c)}{W_n}\longrightarrow m^{-1}(c).          \tag{1}
$$
For nonnegative integers $b_n=n/2+xW_n+o(W_n)$ with fixed
real $x$ and every fixed $c>h_0(x)$,
$$
 \frac{\log\#\{r\in A_n(c):b=b_n\}}{W_n}
     \longrightarrow t\qquad\text{where }h_t(x)=c.           \tag{2}
$$
Both inverses are unique. Both limits hold also on restricting
to $r>0$.

## What the count measures

The construction reserves an initial string of low zero bits
in the numerator and varies the remaining bits. To bound
the total count we must allow other shifts to have smaller
cost than this construction suggests at their binary valuation.

The claim ledger comparisons for translation height, distance
and ball counts give two different scales.
[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_index|L15407]]
estimates growth using rational digits.
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
counts a whole ball and intersections with boxes at the scale
of its squared radius. Here the lower height cutoff is of
order the fourth power of the radius. The least cost in
[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_index|L15786]]
locates the boundary of the range in (1).

## What this does not give

Neither formula counts shifts at equality or with a moving
cost threshold. The proof supplies no effective onset or
description of a typical counted shift. It concerns Haar
inputs. It does not rule out another cycle or an escaping
positive integer orbit.

## Standing

Proved at tier 0, recorded by Plasma AI. The working note
*The height count at every fixed cost* supplies the statement
and argument. A separate Astra reader independent of the
source writer and card author checked the argument through
its inequality (11), assuming the stated inputs. That reading
did not cover the further applications. The card author
(GPT-6) derived the counting argument and the separation of
the remainder here, using the deadline estimate directly
for the restart. No independent verification record is filed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the shell count and remainder
estimate for both denominator ranges from the working proofs
at the stated inputs.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is used for both limits at infinity, two and three with
fixed rational forms in fixed dimension after the tolerance
has been chosen. The library checked the statement against
the page image and imports the theorem.
[[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_index|L15785]]
gives the cost bound away from balance and addition over
separated scales.
[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_proof|The proof of L15786]]
supplies the conditional upper bound and the estimate from
uncovered length at a finite choice of meshes. L15406 supplies
the metric, the box bound, coalescence by a deadline and the
volume bound for the remainder. These inputs are used at tier 0
without repeating their proofs.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/_proof|proof]]
check the two sublist bounds and how the last basis vector
is chosen at each place. Compare with the
[[theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/evidence/_index|finite rank and restart tests]].
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/evidence/main.py
~~~

## Roadmap

How small can a positive excess above the minimum be while
still giving a relative asymptotic for the logarithmic count?
