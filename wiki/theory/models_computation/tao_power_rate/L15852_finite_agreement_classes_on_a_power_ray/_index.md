---
name: theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray
desc: |
  Every class of powers of three that agree at some common
  date with equal adjusted counts is finite. A conditional
  digit estimate bounds how often the odd count stays small
  on a long prefix.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), Proposition 12.1.
id: L15852
statement: |
  Use positive T(2x)=x,T(2x+1)=3x+2 with J_t the odd count
  before t. Put Q(x)=lim_(t->infinity) 2^t 3^(-J_t(x)) T^t x
  allowing infinity. For fixed integers n>=1, j>=0 write
  x_j=3^j n. Relate indices if (T^t x_j,j+J_t(x_j)) agree
  for some common t>=0. Every class is finite. For each
  real A the set of j with Q(x_j)=3^j A is finite. Within
  one escaping component (paths meet at possibly different
  dates and tend to infinity), two indices are related iff
  their Q(x_j)/3^j agree. For any such component with integer
  level i(Tx)=i(x)+(x mod 2), the supremum of Q(x)/x-1
  over its sites with i(x)>=I tends to zero as I tends to
  infinity. For each epsilon>0 there exists Y_epsilon>=1
  such that every escaping x with Q(x)/x>=1+epsilon visits
  [1,Y_epsilon].
  For the following bounds assume hyperplane nonvanishing
  (H) of L15422 from Evertse and Ferretti (2013) Proposition
  12.1. For any H>=2 consecutive nonnegative exponents and
  positive odd n, uniformly for integral R>=1, the number
  with J_H(x_j)<=R is O(R^2 E(H)^O(1)), where
  w=ln(H+exp(exp(e))), E(H)=exp(w ln ln w/ln w).
  For fixed epsilon,eta>0 as H tends to infinity, except
  at o(H) indices uniformly in the interval and odd n,
  each escaping x_j with Q(x_j)/x_j>=1+epsilon makes at
  least H^(1/2-eta) odd departures before first visiting
  [1,Y_epsilon]. In any fixed escaping component its
  level is then at most -H^(1/2-eta)+O(1) with constant
  depending on epsilon, component and level normalization.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14150, L15422, L15425]
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/_proof|_proof]]: Use occupation to force a bounded visit at fixed excess
height. Count laps separately on cycles. One digit-change
estimate bounds all small odd counts simultaneously.

[[theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/evidence/_index|evidence/]]: Check the finite correction product, cycle invariant, and
the binary changes after negating a common carry.

***

**Even with no deadline, each class of exponents agreeing
at a common site, date, and adjusted count is finite.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on the positive integers.
Let $J_t(x)$ count odd departures before $t$. Define
$$
 Q(x)=\lim_{t\to\infty}2^t3^{-J_t(x)}T^t x
          \quad\text{in }(0,\infty].
$$
Continue through all cycles. An orbit escapes if its sites
tend to infinity. Two starts are in one component if their
paths have a common site, possibly at different dates.

**Finiteness.** Fix any positive integer $n$. Write
$x_j=3^j n$ for $j\ge0$. Say $j\sim l$ if for some
integer $t\ge0$,
$$
       (T^t x_j,j+J_t(x_j))=(T^t x_l,l+J_t(x_l)).              \tag{1}
$$
Every equivalence class is finite. Also, for each real $A$,
$$
                    \#\{j\ge0:Q(x_j)=3^j A\}<\infty .        \tag{2}
$$
Within a single escaping component one has
$j\sim l$ if and only if $Q(x_j)/3^j=Q(x_l)/3^l$.

**Forward levels.** In any fixed escaping component choose
an integer level $i$ with $i(Tx)=i(x)+(x\bmod 2)$.
Then
$$
          \sup_{i(x)\ge I}\left(\frac{Q(x)}x-1\right)
                         \longrightarrow0\qquad(I\to\infty)    \tag{3}
$$
where the supremum is over that component. For each
$\epsilon>0$ there is a finite $Y_\epsilon\ge1$ independent
of the component such that every escaping $x$ with
$Q(x)/x\ge1+\epsilon$ visits $[1,Y_\epsilon]$.

**Conditional count and backward levels.** For the rest
of the statement assume the hyperplane nonvanishing
hypothesis (H) of L15422. Put
$$
 w=\ln(H+\exp(\exp(e))),\qquad
 E(H)=\exp\left(\frac{w\ln\ln w}{\ln w}\right)=H^{o(1)}.
$$
For any interval $\mathcal I$ of $H\ge2$ consecutive
nonnegative integers, any positive odd $n$, and any integer
$R\ge1$, uniformly,
$$
           \#\{j\in\mathcal I:J_H(x_j)\le R\}
                       \ll R^2 E(H)^{O(1)} .                   \tag{4}
$$
Fix $\epsilon,\eta>0$. As $H\to\infty$, except at $o(H)$
indices uniformly in $\mathcal I,n$, every escaping $x_j$
with $Q(x_j)/x_j\ge1+\epsilon$ has
$$
 J_{t_j}(x_j)\ge H^{1/2-\eta},\qquad
 t_j=\min\{t\ge0:T^t x_j\le Y_\epsilon\}.                      \tag{5}
$$
In a fixed escaping component its level then satisfies
$i(x_j)\le-H^{1/2-\eta}+O(1)$, with the constant depending
on $\epsilon$, the component, and the level normalization.

## What it says

The date in (1) may vary from pair to pair. Formula (2)
concerns finite completed heights only. A separate cycle
calculation controls (1) when the heights are infinite.
The same multiplier in the digit estimate works for every
odd count through $R$.

## What it does not give

Finiteness gives no bound here on the lengths of all
classes taken together. It allows infinitely many different
finite normalized heights. Nothing here establishes the
existence of an escaping component. The count (4), the
visit bound (5), and its level consequence retain (H).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_index|L15661]]
measures agreement at a specified date. Here the date
is unrestricted. [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_proof|L15343, proof §§2–3]]
uses completed heights and component coordinates.
[[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_index|L15489]]
counts starts on one odd level. The present comparison
fixes a multiplier and varies its exponent of three.
[[theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/_index|L15493]]
controls local parity words on a shorter time scale than
the $H$ steps in (4).

**The search behind "new".** On 2026-12-27 the ledger,
relevant theory pages, research, library cards, and related
pending results were searched for fixed rays, $3^j n$,
completed and normalized heights, and digit changes.
No outside literature search or priority claim is made.

## Standing

Proved at tier 0, with (4), (5), and the backward level
bound conditional. A working argument on fixed rays supplied
the finiteness and digit arguments. The card's author
(GPT-6) read the argument and derived the claims from
the occupation and digit estimates at their stated scopes.
Their proofs are taken as inputs. No independent verification
record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
supplies the elementary count with constant ten on distinct
segments, including finite prefixes. No arithmetic assumption
is used for (1)–(3) or the bounded target.
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]]
specifies (H), the existence consequence of Evertse and
Ferretti's
[[../library/evertse_ferretti_2013_quantitative_subspace/proposition_12_1|Proposition 12.1]]
for reciprocal integer parameters, held at read status
**claims checked**. It enters only through
[[theory/models_computation/L15425_digit_packing/_index|L15425 (5)]],
which under (H) supplies the reciprocal sum for changes
in the lowest $H$ binary digits, with one multiplier base
three. All three claim inputs are tier 0.

## How to verify

In the [proof](_proof.md), distinguish a common date from
a common site. Check why the first visit to a cycle site
has a bounded correction. The
[[theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/evidence/_index|finite checks]]
test the cycle invariant and the common multiplier in (4).

## Roadmap

The class and level assertions are proved at the stated
scope. Removing (H) from this argument requires an
unconditional substitute for the digit sum estimate.
