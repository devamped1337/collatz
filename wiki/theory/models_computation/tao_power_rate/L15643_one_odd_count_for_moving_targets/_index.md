---
name: theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets
desc: |
  One pair of counts recovers all norms of the escaping
  component densities. The target list comes from a finite
  table. Allowing repeat visits at a fixed count fraction
  detects extra cycles instead. Neither limit is evaluated
  numerically.
tags: []
sources: []
id: L15643
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, J_h the odd count
  before h, binary logs, theta=log 3, g=1-theta/2,
  c=g ln 2, and phi the standard normal density. Group
  starts by meeting at possibly different dates. Each
  component C has positive natural density d_C and the
  densities sum to one. Let E be the escaping components.
  For A with at most a+1 sites in each [2^a,2^(a+1)),
  a>=0 integral, F_(A,y)(h,j) sums 1/x over positive
  starts first entering A at y at date h with J_h=j.
  Include date zero. For integer H tending to infinity take
  k<=floor(H/theta) integral with e=2k-H and e/sqrt(H)
  tending to infinity. Put V_A(y)=sqrt((log y+H-theta k)/g)
  F_(A,y)(H,k). Construct A_H processing x=1,...,H. Take
  y at the first t<=H with 2J_t(x)-t=e if present, and
  include y if the quota allows and no smaller start visits
  y by H. For every 1<=r<=infinity both the r-norm of V_(A_H)
  and its supremum over admissible A tend to
  2c phi(0) times the r-norm of (d_C for C in E).
  For r=infinity singletons suffice for the supremum.
  Separately take k=floor(11H/20). The supremum over y>=3
  of the sum of 1/x for T^H x=y, J_H(x)=k tends to
  2c max_C d_C/(2l_C-P_C) over cycles other than {1,2}
  with least period P_C and lap odd count l_C. The same
  holds imposing y<=R_H for any R_H tending to infinity.
  Empty extrema and norms are zero. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13807, L14133, L14199]
created: 2026-12-26T23:06:17Z
updated: 2026-12-26T23:06:17Z
---

# theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_proof|_proof]]: Center each row at the excess from its least visitor.
Use a growing table to select one first target for each
fixed escaping component. At a cyclic endpoint sum a
binomial kernel over whole laps.

[[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/evidence/_index|evidence/]]: Compare two constructions of the moving list and
recover first-hit masses by binomial convolution.
Check complete laps on the cycle of one.

***

**At a single date and odd count, one finite list of first
targets recovers every sequence norm of the escaping
component densities. Counting repeats detects extra cycles.**

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers and
$J_h(x)=\#\{0\le i<h:T^i x\text{ odd}\}$. Write
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 c=\gamma\ln 2,\qquad \phi(t)=e^{-t^2/2}/\sqrt{2\pi}.
$$
All logs without a subscript are binary. Group starts into
components by eventual meeting at possibly different dates.
Write $\mathcal E$ for the escaping components, whose paths
never repeat, and $\mathcal C$ for the components entering
cycles other than $\{1,2\}$. Every component has a positive
natural density $d_C$, and all component densities sum to one.
Use zero for empty norms and maxima.

Take any set $A$ of positive targets, with at most $a+1$
members in $[2^a,2^{a+1})$ for every integer $a\ge0$. For
$y\in A$ let $F_{A,y}(h,j)$ sum $1/x$ on positive starts
whose first visit to $A$ is at $y$ on date $h$ with
$J_h(x)=j$. Include date zero. Take integers $H\to\infty$
and $k=k_H$ satisfying
$$
  0\le k\le\lfloor H/\theta\rfloor,\qquad
  e=2k-H,\qquad e/\sqrt H\to+\infty .
$$
Put
$$
   V_A(y)=\sqrt{\frac{\log y+H-\theta k}{\gamma}}\,
                               F_{A,y}(H,k).
$$
Start with an empty list $A_H$. Process $x=1,\ldots,H$ in
increasing order. At the first $t\in[0,H]$ with
$2J_t(x)-t=e$, take $y=T^t x$. Skip $x$ if there is no
such date. Add $y$ if the quota allows and no smaller
positive start visits $y$ by date $H$. This last test
includes all smaller starts, even those that added nothing.

For every $1\le r\le\infty$,
$$
 \lim_H\|V_{A_H}\|_r=\lim_H\sup_A\|V_A\|_r
       =2c\phi(0)\|(d_C)_{C\in\mathcal E}\|_r .                 \tag{1}
$$
For $r=\infty$ the supremum can use just singletons.

Separately put $k=\lfloor11H/20\rfloor$. Write $P_C,l_C$
for the least period and the number of odd departures in a
lap for $C\in\mathcal C$. Then
$$
  \lim_H\sup_{y\ge3}
        \sum_{\substack{T^H x=y\\J_H(x)=k}}\frac1x
    =2c\max_{C\in\mathcal C}\frac{d_C}{2l_C-P_C}.              \tag{2}
$$
The same limit holds with $y\le R_H$ for any $R_H\to\infty$.

## What it says

The count $\lfloor11H/20\rfloor$ works for both formulas.
At that count, vanishing of both finite tests on one
unbounded subsequence is equivalent to every positive start
reaching one. Each sum at $y$ only needs starts through
$2^H3^{-k}y$ by the affine formula for the shortcut.
The first test also works at the critical count
$\lfloor H/\theta\rfloor$.

## What it does not give

The limits supply no estimate forcing either mass to vanish.
The critical count in (1) is outside the assertion of (2).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]] gives the uniform local limit after recentering by
a first visitor. [[theory/models_computation/tao_power_rate/L14532_sublinear_exit_samples/_index|L14532]] uses sites before an exit,
with both counts shifted separately for each label.
[[theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date/_index|L15030]] selects central strict arrivals at a minimum
that continues to a given excess. [[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/_index|L15483]] recovers norms
of the escaping masses by differences of endpoint sums
over all odd counts. Here one common pair of counts works
on the entire selected list. The table needs no test of
whether a start escapes. The unrestricted maximum in (2)
also uses that pair and includes every lap.

**The search behind "new".** On 2026-12-26 the ledger,
related theory, research pages, and library cards were
searched for first arrivals, sparse targets, recentered
joint laws, least visitors, landing dates, odd counts,
and harmonic endpoint masses. The comparison is within
the corpus. No outside literature search was made.

## Standing

Proved, tier 0. The card author, Codex (GPT-6), derived
the finite selection and the lap sums. A separate
Codex (GPT-6) argument supplied the extension to the
critical count. The author read that argument in full
and derived the extension here. Another Codex (GPT-6)
reader independent of both writers checked the source
arguments, including the uniform tail and the critical
count. No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] gives the probability law
of the tilted minimum. [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]] gives positive density on
each component. [[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]] gives the first-label law, the
binomial representation, and its uniform source estimate.
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]] supplies the product bound and the strip estimates
used with polynomial weights. All are tier 0. The author
checked the cited estimates and their use here without
rederiving the underlying comparison of ternary residues.

## How to verify

In the [proof](_proof.md) check the small heights at the
critical count, the exclusion of competing first labels,
and the drift of the walk used to sum whole laps.
The [[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/evidence/_index|finite checks]] compare target lists and exact
first-arrival arrays and test the lap identity on the
known cycle.

## Roadmap

The two limits are established at the stated standing.
Their simultaneous vanishing is unresolved.
