---
name: theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape
desc: |
  In an escaping component, count the starts meeting one fixed
  start after the same number of odd returns. Their upper count
  exponent is determined by growth of the least units on future
  levels. The reciprocal sum converges even at exponent one.
tags: []
sources: []
id: L15489
statement: |
  One shortcut step is x/2 if even, (3x+1)/2 if odd.
  On positive odds use g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x).
  A unit is a positive odd integer prime to three. Let u be
  a unit with S^i u tending to infinity. For every integer j let
  Z_j be the set of positive odd x with S^a x=S^b u for some
  integers a,b>=0 with b-a=j. Let V_j be its least unit and
  eta=liminf_(j->+infinity) log_2(V_j)/j. Then 0<=eta<=log_2(3/2).
  Let sigma be the unique s in [log_2(3/2),1] satisfying
  3^(s-1)/(2^s-1)=2^(s eta). On each fixed Z_j, also on
  restricting to units, the infimum of s>0 with convergent
  sum of x^(-s) equals sigma. So does the limsup as X tends
  to infinity of log count through X divided by log X. The
  sum at s=1 is bounded by an absolute constant.
  For any positive odd unit y and fixed 0<s<=1, sum
  (3^n/2^H)^s over positive odd x with S^n x=y, H the
  duration in shortcut steps, requiring 3^i<2^h for each
  suffix of i>0 returns of duration h. As n grows the sum is
  (3^(s-1)/(2^s-1))^n 2^o(n) uniformly in y, also when
  x must be a unit. [map: odd return S of shortcut T]
status: proved
tier: 0
depends_on: [L14148, L14301, L14430]
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_proof|_proof]]: Cut inverse paths at successive minima taken from the right.
At each odd level only logarithmically many future minima
per octave are possible when the least units grow exponentially.

[[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/evidence/_index|evidence/]]: Check inverse excursion widths and all block drops. Compare
a finite odd level with the corresponding first-entry rows,
and check suffix multipliers at the least sites.

***

**In an escaping component the least units at later odd levels
determine the growth exponent of the starts that meet a given
start at equal odd depth.**

## Statement

Use binary logarithms. Write $T(2v)=v$, $T(2v+1)=3v+2$ on
positive integers. On positive odds put
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)/2^{g(x)},\qquad
 H_n(x)=\sum_{i=0}^{n-1}g(S^i x).
$$
A unit is a positive odd integer prime to three. Write
$$
 \theta=\log_2 3,\qquad
 L(s)=\frac{3^{s-1}}{2^s-1}.
$$

**One level.** Suppose $u$ is a unit with $S^i u\to\infty$.
For each $j\in\mathbb Z$ put
$$
 \begin{aligned}
 Z_j&=\{x\text{ positive odd}: S^a x=S^b u
                 \text{ for some }a,b\ge0,\ b-a=j\},\\
 V_j&=\min\{x\in Z_j:3\nmid x\},&
 \eta&=\liminf_{j\to+\infty}\frac{\log_2 V_j}{j}.
 \end{aligned}
$$
All levels contain units and $0\le\eta\le\theta-1$. There is
a unique $\sigma\in[\theta-1,1]$ with $L(\sigma)=2^{\sigma\eta}$.
For each fixed $j$, taking $Z=Z_j$ or just the units in $Z_j$,
$$
 \inf\left\{s>0:\sum_{x\in Z}x^{-s}<\infty\right\}
  =\limsup_{X\to\infty}\frac{\log_2\#(Z\cap[1,X])}{\log_2 X}
  =\sigma.                                                     \tag{1}
$$
In all cases $\sum_{x\in Z}1/x$ has an absolute upper bound.

**Inverse sum.** Without any escape assumption, take a unit $y$.
For $0<s\le1$ fixed, sum over positive odd $x$ with $S^n x=y$
subject to
$$
 3^i<2^{H_n(x)-H_{n-i}(x)}\qquad(1\le i\le n).
$$
As $n\to\infty$, uniformly in $y$ and also for unit starts alone,
$$
 U_n(s,y)=\sum_x\left(3^n 2^{-H_n(x)}\right)^s
                = L(s)^n 2^{o_s(n)}.                          \tag{2}
$$

## What it says

For $j=0$ the two starts meet at equal odd depth, which allows
different numbers of shortcut steps. The exponent in (1) is one
exactly when $\eta=0$. Even in this case the reciprocal sum
would converge.
At the other extreme, $\eta=\theta-1$ gives $\sigma=\theta-1$.

The test in (2) bounds the homogeneous multiplier at every suffix.
Actual arrivals staying strictly above $y$ until their last
shortcut step attain that same exponential rate.

## What it does not give

The lower growth rate concerns the smallest unit at each level.
Whether the chosen start has the same rate remains open here.
The proof gives no convergence decision at $\sigma<1$ itself,
no assertion that an escape exists, and no exclusion of one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|L14035]]
sums powers of the reciprocal square masses of equal-depth classes.
[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|L15343]]
uses the largest shortcut labels on the levels to compare two
sets of winning records. Here (1) gives the convergence exponent
within a single such level.

[[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|L15025]]
maximizes fixed-duration counts without the suffix condition.
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]]
gives the minimum across unit targets for a stronger arrival
test, assuming the finite-place rational Subspace Theorem.
The sum (2) uses all durations at a single target. The lower
bound here uses a constant profile with no positive tilt.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for odd levels,
synchronous and synchronized odd dates, equal odd counts, the
exponent or abscissa of convergence, and the ratio $L(s)$.
The search found no earlier formula (1) in that material.
No outside priority search was made.

## Standing

Proved at tier 0. Astra working arguments on strict inverse
counts and meetings on an escaping orbit gave both statements.
A separate Astra reader checked the inverse count, the
completed-height argument for the level exponent, and the
shorter derivation here, independently of the source writers
and the card author. The Astra card author read and rederived
the arguments used for (1) and (2), using exact dates of future
minima in the inverse count. The proof here cuts at ordinary
odd minima and uses an estimate on each octave in place of a
sum over all future levels. The cited results below are taken
at their recorded standing. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
bounds the number of blocks at a fixed residue for the upper
bound in (2).
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
supplies strict arrivals of one prescribed duration at all unit
targets for the lower bounds in (2) and (1).
[[theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths/_index|L14430]]
bounds the reciprocal sum in (1) by its elementary clause at
power one.

## How to verify

In the [proof](_proof.md) check the order of scale selection
before applying the block estimate. Check the completed heights
of future minima at fixed level and the use of just one inverse
row at a time in the lower bound.
The [finite checks](evidence/_index.md) test inverse excursions
and compare meetings with first entries on a finite orbit.

## Roadmap

A count bound on one level strictly below the exponent in (1)
would exclude an escape with the corresponding $\eta$. A bound
through a fixed number of returns alone would leave starts
that meet later untreated.
