---
name: theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray
desc: |
  A ray of positive dyadic targets gives a series over first
  visits to one for the reflected shortcut. At a fixed number
  of even departures the full row and its part prime to three
  have exponential base three halves. The series may be infinite.
tags: []
sources: []
id: L15547
statement: |
  Use T(x)=x/2 if even and (3x+1)/2 if odd. Take B=3/2 and
  odd C>=3. From y_n=C B^n-1, n>=0, allow any finite list
  of steps z -> 2z or z -> (2z-1)/3, the latter
  only for 2z=1 mod 3. On this set of targets let R_m(z) sum
  3^m 2^(-sum g_i) over m positive integer gaps acting in order
  by P_g(z)=(2^g z-1)/3 with 2^g z=1 mod 3 at each step.
  Include the empty list. R(z)=lim_m R_m(z) exists, is finite,
  is positive exactly at units modulo three, and satisfies
  R(z)=sum_g 3*2^(-g) R(P_g(z)) over admitted gaps. On positive
  integers take U(v)=v/2 if even and (3v-1)/2 if odd. Let V_t
  consist of odd v reaching 1 with t even departures before
  first arrival, counting time zero as a visit, and let r(v)
  count odd departures before it. Write V_t^* for the members
  prime to three. As t tends to infinity, #V_t and #V_t^*
  are both B^(t+o(t)). For each n, B^(-n) R(y_n) equals the sum over
  t>=0 of 2^(-t) times the sum of R(C 2^t-v) over v in V_t
  with r(v)<=n. These values increase weakly to H_* in
  (0,infinity], given by the same sum without the cut on r.
  [map: inverse shortcut T and reflected shortcut U]
status: proved
tier: 0
depends_on: [L14148, L14157, L14451]
created: 2026-12-26T11:35:13Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_proof|_proof]]: Uniformity of the visitor law removes the doubling remainder
from the shortcut equation. The reflected tree then gives
the series, and an extra ternary digit preserves unit starts
in the lower count.

[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/evidence/_index|evidence/]]: Compare complete reflected rows with padded inverse lists
and check the two-branch recursion by exact geometric sums.

***

**The limiting height along a prescribed dyadic ray is a
series formed from the ternary density at positive integers.**

## Statement

Use the shortcut $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$
for odd $x$. Fix an odd integer $C\ge3$ and set
$$
 B=3/2,\qquad y_n=CB^n-1\quad(n\ge0).
$$
Let $\mathcal D_C$ consist of these targets and all points
obtained from them by finitely many steps $z\mapsto 2z$ or
$z\mapsto(2z-1)/3$. Allow the second step only if
$2z\equiv1\bmod3$. Use inversion of two for residues of dyadic
rationals.

An inverse gap $g\ge1$ is an integer with $2^g z\equiv1\bmod3$
at the current target. It acts by $P_g(z)=(2^g z-1)/3$.
A list $G$ acts in order, using the target reached at each step.
Let $h(G)$ be its total duration $\sum_i g_i$. Put
$$
 R_m(z)=\sum_{\substack{G\ \mathrm{admitted\ at}\ z\\ |G|=m}}
                  3^m 2^{-h(G)},\qquad R_0=1 .
$$
Throughout $\mathcal D_C$ the limit $R(z)=\lim_m R_m(z)$
exists and is finite. It is positive exactly when $3\nmid z$,
and
$$
 R(z)=\sum_{\substack{g\ge1\\2^g z\equiv1\bmod3}}
              3\,2^{-g}R(P_g(z)).                              \tag{1}
$$

On the positive integers define the reflected shortcut
$$
 U(v)=\begin{cases}
 v/2 & v\ \mathrm{even},\\
 (3v-1)/2 & v\ \mathrm{odd}.
 \end{cases}
$$
Let $V_t$ consist of the positive odd $v$ reaching one with
exactly $t$ even departures before the first visit. Let $r(v)$
count the odd departures before that visit. Include $v=1$ at
time zero. Write $V_t^\times=\{v\in V_t:3\nmid v\}$. Then
$$
 \#V_t=B^{t+o(t)},\qquad
 \#V_t^\times=B^{t+o(t)}\qquad(t\to\infty).                     \tag{2}
$$

For every $n\ge0$,
$$
 B^{-n}R(y_n)=\sum_{t\ge0}2^{-t}
           \sum_{\substack{v\in V_t\\r(v)\le n}}R(C2^t-v).
                                                                    \tag{3}
$$
These quantities are nondecreasing and
$$
 H_*=\lim_{n\to\infty}B^{-n}R(y_n)
    =\sum_{t\ge0}2^{-t}\sum_{v\in V_t}R(C2^t-v)
    \ \in (0,\infty].                                             \tag{4}
$$

## What it says

All the arguments in row $t$ lie in $[(C-1)2^t,C2^t)$.
An average of $R(C2^t-v)$ over $v\in V_t$ bounded by
$O((4/3-\epsilon)^t)$ for some $0<\epsilon<4/3$ would give
convergence by (2). Indeed the exponential base for the sum
including the factor $2^{-t}$ would be at most
$B(4/3-\epsilon)/2<1$.

## What it does not give

Finiteness at every fixed target in (3) leaves the limit in
(4) undetermined. No choice of $C$ is proved to have finite
$H_*$. Equation (1) is asserted here on $\mathcal D_C$ only.

## What was on file and what is new

[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903]]
matches paths at $-1$ to positive odd targets agreeing in
their low ternary digits. The
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_proof|proof of L14157, (4)]]
and `atom_shift` in
`paper/parts/p04_backward_tree/two_largest_classes.tex`
already give the displaced sum at finite depth. Their
normalization is $D_m=B^{-m}R_m$. Replacing the terminal factor
$R_m$ by its pointwise limit in that countable sum requires
control of the tail. Here the uniform visitor estimate gives
that control through the shortcut recursion. We then allow the
displacement depth $n$ to grow.

[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
gives convergence at positive odd integers. The
[[research/models_computation/tao_power_rate/fixed_ternary_addresses|fixed-address calculation]]
compares the limiting masses $D_m$ to the mass at $-1$.
The supremum in L14451 bounds each excess row. The lower
bound in (2) keeps both the address and the unit condition.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library, and pending pages were searched for fixed
excess, the negative fixed point, reflected predecessors,
$N_{h,e}(-1)$, $CB^n-1$, $C2^t-v$, $R(2^j y)$, and $d(2^j y)$.
The comparison includes the paper's displaced sum. No outside
literature search was made or priority inferred.

## Standing

Recorded at tier 0. Astra writers supplied the working argument
for the series and a separate restriction of the pointwise
input to the dyadic trees. An Astra reader independent of the
writers and the card author checked both arguments and gave the
direct proof of the doubling tail from uniformity in the target.
The Astra card author read both texts in full and derived the
proof below, including the fixed-address lower bound. The
listed inputs were read for their stated estimates. Their
proofs are not rederived here. No independent verification
record is filed.

**Dependency roles.** The first section of the proof of
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|L14157]]
gives the reflected tree and its padding.
[[theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_index|L14451 (1)]]
bounds its rows from above.
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
gives the matching lower exponent by a constant profile.
The paper's `ll_fixed_target` supplies the fixed integer
limits and `first_arrivals_at_one` and `first_visit_series`
supply the visitor estimates. Section 1 of the proof gives
their paths and specializations.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_proof|proof]]
check the two limits in the doubling estimate, the unit
condition after reversing the word, and the normalization in
(3). The [[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/evidence/_index|finite checks]]
compare reflected first visits with exact inverse lists and
sum the gaps by periods at small depths.

## Roadmap

Convergence in (4) would give the finite height required in
[[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_index|the description of nonintegral sites]].
It would still leave a separate test for a uniform positive
lower bound on the ratio of the lift to its height.
