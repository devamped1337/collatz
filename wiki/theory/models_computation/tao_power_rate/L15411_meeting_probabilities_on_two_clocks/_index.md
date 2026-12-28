---
name: theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks
desc: |
  For translated starts that never agree in both site and
  odd count, the chance of meeting at equal time has a sharp
  ceiling on each of two clocks. Requiring a second meeting
  with a prescribed lag on each recovers the sums of squared
  component densities by both periods. The limits assume the
  finite-place rational Subspace Theorem. Their values are open.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L15411
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, 2 and 3. On positive integers let T and U halve
  evens and send odd y to (3y+1)/2 and 3y+1 respectively.
  Take x uniform on the integers of [1,X] or [X,2X),
  1<=k<=X integral. Let tau be the first date of equal
  T sites and equal counts of earlier odd T sites for
  x,x+k, infinity if absent. For V=T,U let E_V(a) mean
  V^j x=V^(j+a)(x+k) for some j>=0. Components C under
  meeting at arbitrary dates have natural densities d_C>0
  summing to one. On cyclic C let p_C,P_C be the least
  T,U periods, P_C=p_C plus the odd count of a T lap.
  Uniformly in k as X tends to infinity, conditional on
  tau=infinity, the probability of E_V(0) tends to
  S_V=sum over cyclic C of d_C^2/r_C, with r_C=p_C for
  T and P_C for U. Unconditionally the probability of
  no equal-date V meeting is asymptotic to
  (1-S_V) Pr(tau=infinity). S_T<=1/2, S_U<=1/3,
  each equality separately iff all positive starts reach 1.
  Under the same conditioning the probability of any common
  site tends to sum_C d_C^2 over all components. For fixed
  positive integers a,b the joint probability of E_T(0),
  E_T(a), E_U(0), E_U(b) tends to M(a,b), the sum of
  d_C^2/(p_C P_C) over p_C dividing a and P_C dividing b.
  Thus the mass sum d_C^2 at exact periods p,P is pP times
  sum over a|p,b|P of mu(p/a) mu(P/b) M(a,b).
  [map: shortcut T and ordinary U]
status: proved
tier: 0
depends_on: [L13795, L15409]
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_proof|_proof]]: A change of two integer coordinates separates the two
phase readings. On an escaping tail take arbitrary finite
quotients before passing to the limit in the modulus.

[[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/evidence/_index|evidence/]]: Compare direct lag tests with two phase readings on neighbors.
Recover two weights from an exact mixture of cycles whose
periods have common divisors.

***

**Among translates that never agree in both site and odd count,
the limiting chance of ever meeting at equal time is at most
one half on the shortcut clock and one third on the ordinary
clock, with either equality equivalent to full convergence.**

## Statement

Assume the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]]
at infinity, $2$ and $3$. On positive integers let $T,U$ both
halve evens, with $Ty=(3y+1)/2$ and $Uy=3y+1$ on odds. Let
$J_t(y)$ count odd departures in the first $t$ steps of $T$.
Continue after any repetitions. Sample $x$ uniformly among the
integers of $[1,X]$ or of $[X,2X)$ and take an integer
$1\le k\le X$. Put
$$
 \tau=\inf\{t\ge0:T^tx=T^t(x+k),\ J_t(x)=J_t(x+k)\}.
$$
An empty infimum is infinity. For $V=T,U$ and integers $a\ge0$
put
$$
 E_V(a)=\{V^j x=V^{j+a}(x+k)\text{ for some integer }j\ge0\}.
$$

Two starts are in the same **component** if their forward paths
intersect, allowing different dates. Both maps give the same
components. Their natural densities $d_C$ are positive and sum to
one. Let $\mathcal C$ be the cyclic components. For $C\in\mathcal C$
write $p_C,q_C$ for the duration and odd count of its least
shortcut lap. Its least ordinary period is $P_C=p_C+q_C$.
Write $r_C(T)=p_C$ and $r_C(U)=P_C$.

The following limits hold as $X\to\infty$, uniformly in $k$.
Use $\Pr_*$ for probability conditional on $\tau=\infty$.

* For $V=T,U$,
  $$
    \Pr_*(E_V(0))\longrightarrow
       S_V=\sum_{C\in\mathcal C}\frac{d_C^2}{r_C(V)}.
  $$
  Unconditionally,
  $\Pr(E_V(0)^c)\sim (1-S_V)\Pr(\tau=\infty)$.
  The bounds $S_T\le1/2$ and $S_U\le1/3$ are sharp in the sense
  that each is attained if and only if **every positive integer
  reaches one**.
* The probability under $\Pr_*$ of any common site, allowing
  arbitrary dates, tends to $\sum_C d_C^2$ over all components.
* For fixed positive integers $a,b$,
  $$
    \begin{aligned}
    M(a,b)&=\lim_{X\to\infty}
        \Pr_*\big(E_T(0)\cap E_T(a)\cap E_U(0)\cap E_U(b)\big)\\
      &=\sum_{\substack{C\in\mathcal C\\p_C\mid a,\ P_C\mid b}}
          \frac{d_C^2}{p_C P_C}.
    \end{aligned}
  $$
  Each event may use its own witness date. For positive $p,P$,
  with $\mu$ the Möbius function,
  $$
    \sum_{\substack{C\in\mathcal C\\p_C=p,\ P_C=P}} d_C^2
      = pP\sum_{a\mid p,\ b\mid P}
             \mu(p/a)\mu(P/b) M(a,b).
  $$

## What it says

The single shift $k=1$ suffices in all these formulas. At
$(p,P)=(2,3)$ the only possible lap consists of one odd step
and one even step. Its odd site solves $4y=3y+1$, so the sum
there is the square of the density reaching one. Subtracting
all the cyclic sums from the common-site limit leaves the
sum of squared densities of escaping components. A positive
orbit without repetition eventually leaves every finite set.

## What it does not give

The limits are unevaluated. A sum at given periods need not
separate components sharing those periods. The event
$\tau=\infty$ uses the infinite trajectory. A finite experiment
for smaller shifts is given in
[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|the law of arrival times and meeting lags]].

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14392_joint_collisions_on_two_clocks/_index|L14392]] treats the two phases on a single random start and
collisions of independent draws. Its late observations give the
same sums $S_T,S_U$. [[theory/models_computation/tao_power_rate/L15091_independent_orbits_with_prescribed_delays/_index|L15091]] gives prescribed shortcut delays
for independent orbits. [[theory/models_computation/tao_power_rate/L14310_arrivals_with_a_prescribed_range_of_delays/_index|L14310]] obtains the shortcut ceiling
for $n,5n$ and treats windows of allowed delays.
The [[research/models_computation/tao_power_rate/meeting_time_densities|meeting-time experiment with a shared midpoint parameter]]
recovers first powers of basin densities by period. [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives independent component labels on permanent disagreement
for small affine changes. Here the starts differ by a prescribed
translation all the way up to $X$. The two-clock meeting test
on permanent disagreement and the recovery by *both* periods
follow from the stronger phase law in [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]].

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library pages were searched for permanent disagreement,
ordinary and simultaneous meetings, two clocks, delays, uniform
phases, period pairs and squared component densities. Related
passages in the paper were also checked. This comparison concerns
the local corpus. No outside priority is claimed.

## Standing

Recorded at tier 0. An Astra writer gave the meeting argument
in a working text. An Astra reader independent of the writer
and the card's author challenged the argument in a separate
context with the earlier label law assumed. The card's author,
Astra in a further context, read the argument and assessment,
derived the proof here and read the inputs below for the
statements used without rederiving them. No independent
verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]] supplies the natural component
law, positivity of the conditioning probability for large $X$
and the conditional product law with finite clock readings.
For the integer limits its residue comparison uses the
finite union of proper subspaces in
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, $2$ and $3$, with fixed
dimension, coordinate forms except for one sum at $2$, and
$\epsilon=1/12$. The library checked the statement. The proof
of the published theorem was not verified.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]] at ternary precision zero gives
strict positivity for each occupied component.

## How to verify

In the [proof](_proof.md) check where the completed shortcut
steps fall in ordinary time, surjectivity of the joint phase
map, and the order of the limits that discard nonperiodic
equal-time meetings. The
[[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/evidence/_index|finite checks]]
compare the phase rules with iteration and test the two divisor
inversions on a mixture with overlapping divisors.

## Roadmap

For $k=1$, prove $6M(2,3)=1$. Since the least possible
periods are $2,3$, the left hand side is exactly the square
of the density reaching one. The formulas leave its value open.
