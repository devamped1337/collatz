---
name: theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods
desc: |
  Sum normalized counts of strict returns of the odd excess
  at the critical size over all even dates. Finiteness is
  equivalent to having finitely many positive cycles. An
  absolute lower bound counts their extra periods. A single
  date also gives a lower bound on a fixed relative interval.
tags: []
sources: []
id: L15654
statement: |
  Use positive T(2v)=v, T(2v+1)=3v+2, binary log, theta=log 3,
  gamma=1-theta/2, D_i twice the odd count through i steps
  minus i, and L15652 for cycle quantities and phase functions.
  For even p>=4 let F_p(X) count 1<=x<=X with D_p(x)=0 and
  D_i(x)<0 for 0<i<p. For real g>=0 let S(g) be the sum
  over even p>=4 of F_p(2^(gamma p-g))/2^(gamma p-g). Sum
  over extra positive cycles C other than {1,2} with least
  period P_C and largest site Y_C. Uniformly for every g>=0,
  S(g)>=c sum_C P_C for an absolute c>0. It is finite for
  every g iff there are finitely many cycles, infinite at
  every g otherwise, and zero identically with no extras.
  With a nonempty finite extra list S(g)=G(g)+o(1) as g
  tends to infinity, where G(g) is the sum of H_w(-g+1-theta)
  over odd w on extra cycles with R_C(w)=0. G is bounded,
  positive, nonconstant on every open interval, with long
  interval mean sum_C delta_C d_C/b_C. For absolute kappa
  in (0,1) and c1,c2>0, all sufficiently large even p and
  X_p=2^(gamma p), p^(3/2)(F_p(X_p)-F_p(kappa X_p))/X_p
  is at least c2 times the sum of P_C log(1/b_C)/b_C over
  extra cycles with log(2Y_C)/b_C<=c1 sqrt p.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13856, L13889, L14147, L14150, L14158, L14207, L15652]
created: 2026-12-26T23:13:35Z
updated: 2026-12-26T23:13:35Z
---

# theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_proof|_proof]]: Sum first visits at one ballot height by integrating
the killed walk recursion. Recover the phase by adding
laps. A uniform lower bound for arrivals at outside
parents gives a contribution per record and per date.

[[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/evidence/_index|evidence/]]: Check strict returns by their middle words, verify the
relative size by products, and compare direct marked
first visits with the reflected walk iteration.

***

**At the critical size, summing normalized strict return
counts over all dates gives a finite value exactly when
the list of positive cycles is finite.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Write $\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$,
$J_i$ for the number of odd departures through $i$ steps,
$D_i=2J_i-i$ and $M_i=\max_{0\le j\le i}D_j$. For even
$p\ge4$ put
$$
 \begin{aligned}
 F_p(X)&=\#\{1\le x\le X:D_p(x)=0,\ D_i(x)<0\ (0<i<p)\},\\
 S(g)&=\sum_{p\ge4,\ p\ {\rm even}}2^{g-\gamma p}
                   F_p(2^{\gamma p-g})\qquad(g\ge0).
 \end{aligned}
$$
Use [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652]] for the first-visit measure $\mu_w$, function
$H_w$ and reverse height $R_C(w)$. All sums over cycles
here are over positive cycles other than $\{1,2\}$, each
counted once. Use $P_C,m_C,Y_C,d_C$ for least period, odd
departures per period, largest site and natural basin density,
and put
$$
 \Delta_C=2m_C-P_C,\quad\delta_C=\Delta_C/P_C,\quad
 \lambda_C=P_C-\theta m_C,\quad b_C=\lambda_C/(\gamma P_C).
$$

For an absolute $c>0$ and every real $g\ge0$,
$$
                        S(g)\ge c\sum_C P_C .                 \tag{1}
$$
The sum $S(g)$ is finite at every $g$ for finitely many
cycles, infinite at every $g$ for infinitely many cycles,
and identically zero with no extra cycle.

For a nonempty finite list of extra cycles, as $g\to\infty$,
$$
 S(g)=G(g)+o(1),\qquad
 G(g)=\sum_C\sum_{\substack{w\in C\ {\rm odd}\\ R_C(w)=0}}
                         H_w(-g+1-\theta).                   \tag{2}
$$
The function $G$ is positive, bounded and nonconstant on
every open interval. Its mean on intervals whose lengths
tend to infinity is $\sum_C\delta_Cd_C/b_C$.

There are absolute $0<\kappa<1$ and $c_1,c_2>0$ such that,
for all sufficiently large even $p$ and $X_p=2^{\gamma p}$,
$$
 \frac{p^{3/2}}{X_p}\big(F_p(X_p)-F_p(\kappa X_p)\big)
 \ge c_2\sum_{\log(2Y_C)/b_C\le c_1\sqrt p}
               \frac{P_C\log(1/b_C)}{b_C}.                  \tag{3}
$$

## What it says

A single extra cycle forces a positive lower bound in (3)
at every large even date. Infinitely many force divergence
of its left side. In (1) the same period bound holds even
after shrinking every cutoff by a common factor and dividing
by the smaller cutoff.

## What it does not give

The argument gives no effective value of the absolute
constants and no matching upper bound in (3). It does
not show that any extra cycle exists or exclude one.
Strict returns at these cutoffs do not detect escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]] bounds periods through balanced reciprocal sums in
moving log windows without the strict return requirement.
[[theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_index|L14362]] measures strict returns at one date on a log scale
with reciprocal weights. [[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857]] integrates a reciprocal
height law in the basin of one. Here the sum in (1) runs
over dates with the cutoff tied to each date. The proof
retains a first-visit product at a prescribed height and
obtains (3) on a fixed relative interval.

**The search behind "new".** On 2026-12-26 the comparison
used the ledger, power rate theory and research pages,
research frontiers and library cards for strict returns,
balanced counts, ballot heights, $D_i<0$ and killed walks.
No outside search was made.

## Standing

Proved, tier 0. The GPT-6 card author derived the strict
return argument, including the uniform parent bound and
the marked first-visit law, using a working argument on
reciprocal heights. The author read that argument through
its Green integral and rederived the required identity.
A separate GPT-6 research reader independent of the writer
of the reciprocal argument and the card author read the
integral, strict return argument and this proof. No
independent verification record is filed.

**Dependency roles.** The inputs are tier 0.
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652]] supplies the phase, cycle bounds and record count,
as well as the stopped recursion used in the lower bound.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] gives the class comparison for the barrier and the
allowance vector. [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]] bounds the correction on distinct
odd departures. [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]] gives the marked first-visit law
without the barrier. [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]] supplies the uniform count of
arrivals in the last segment. The parent construction of
[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]] is restricted by the elementary occupation bound
of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]], with no use of its Subspace Theorem clause.
The author rederived the parent construction and checked
the earlier input statements at these scopes without
deriving their general estimates.

## How to verify

In the [proof](_proof.md) check absolute integration in (9),
the cutoff equality in (10) and the errors at moving
targets in (11). In (14) check that the last outside odd
departure identifies each prefix uniquely.
The [[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/evidence/_index|finite checks]]
test the middle word, the relative size and the signed
recursion with its product retained.

## Roadmap

The summability criterion and period bounds are proved.
A vanishing subsequence of the left side in (3) would
exclude extra cycles. These estimates do not supply it.
