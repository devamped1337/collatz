---
name: theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count
desc: |
  Downward jumps in the signed count below a lifted
  height recover the largest and the total mean correction
  product on escape. Upward jumps vanish at the same scale
  away from short returns. The sign of the cumulative
  discrepancy remains open in general.
tags: []
sources: []
id: L15857
statement: |
  On positive integers take T(2x)=x, T(2x+1)=3x+2,
  U(x)=(3x+2^v_2(x))/2, J_h the odd count before h,
  D_h=2J_h-h, c=ln(4/3)/2, phi the standard normal density.
  Group starts by meeting under T at possibly different
  dates. On each escaping component C let kappa_C be the
  natural mean of the infinite product of 3u/(3u+1) over
  odd departures, extended by zero off C. These means
  exist and are positive. Their sum kappa is the limit
  of #(x: lim_m (2/3)^m U^m(x)<=X)/X as X tends to infinity.
  For k>=1 let H=2k, A_k(Y)=#(x: U^k(x)<=Y),
  F_k(Y)=A_k(Y)-2 A_k(Y/2). At odd y>=1 put
  B_k(y)=(F_k(2^k y-1)-F_k(2^k y))/((4/3)^k y).
  With N(h,j,y)=#(x: T^h x=y, J_h=j), the numerator
  equals 2 N(H-1,k,y)-N(H,k,y). Let Y_H contain exactly
  the odd y in [3,2^ceil(sqrt H)] with no return in
  1,...,H. Process x=1,...,H in order. Take y just before
  the first attainment of D_t=floor(sqrt H)+1 by H if any.
  Select it in S_H if y in Y_H, no smaller start reaches y
  by H, its octave [2^a,2^(a+1)) has fewer than a+1 selected
  sites, and neither direction between y and a selected site
  takes at most H steps. As k tends to infinity, H times
  the maximum positive part of B_k on Y_H tends to
  2c phi(1) max_C kappa_C, H times the maximum negative
  part tends to zero, and H sum_(y in S_H) B_k(y) tends
  to 2c phi(1) kappa. Empty extrema are zero.
  [map: positive shortcut T and lift U]
status: proved
tier: 0
depends_on: [L13778, L13897, L14133, L14150, L14316]
created: 2026-12-27T02:27:52Z
updated: 2026-12-27T02:27:52Z
---

# theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/_proof|_proof]]: Express the jump as a difference of two arrival counts.
Normalize by the height of each count before taking the
binomial difference. The resulting source measures the
product through entry. Select separated odd sites just
before the excess crosses its threshold.

[[theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/evidence/_index|evidence/]]: Compare exact lifted jumps with inverse counts and
recover normalized first arrivals from the signed
source. Test the first site retained by the table.

***

**The largest downward jump on a finite set of heights
measures the largest escaping component by its correction
product. A sum over selected jumps measures the total.**

## Statement

On positive integers use
$$
 T(2x)=x,\qquad T(2x+1)=3x+2,\qquad
 U(x)=\frac{3x+2^{v_2(x)}}2.
$$
Let $J_h(x)$ count odd departures before date $h$ under
$T$ and put $D_h(x)=2J_h(x)-h$. Write
$c=\ln(4/3)/2$ and $\phi$ for the standard normal density.
Two starts belong to the same component if their shortcut
paths meet, allowing different dates. Write $\mathcal E$
for the components with no repeated sites. Put
$$
 q(x)=\prod_{u\ {\rm odd}}\frac{3u}{3u+1},\qquad
 Q(x)=\lim_{m\to\infty}(2/3)^m U^m(x),
$$
using all odd departures in order, including repeats.
Then $Q(x)=x/q(x)$, infinite on every periodic basin.
The following limits exist, with $\kappa_C>0$ for each
$C\in\mathcal E$,
$$
 \kappa_C=\lim_{X\to\infty}\frac1X
       \sum_{\substack{x\le X\\x\in C}}q(x),\qquad
 \kappa=\sum_{C\in\mathcal E}\kappa_C
       =\lim_{X\to\infty}\frac1X\#\{x:Q(x)\le X\}.              \tag{1}
$$

For integers $k\ge1$ put $H=2k$ and define
$$
 \begin{aligned}
 A_k(Y)&=\#\{x:U^k(x)\le Y\},\qquad
 \Phi_k(Y)=A_k(Y)-2A_k(Y/2),\\
 B_k(y)&=\frac{\Phi_k(2^k y-1)-\Phi_k(2^k y)}{(4/3)^k y},\\
 N(h,j,y)&=\#\{x:T^h x=y,\ J_h(x)=j\}.
 \end{aligned}
$$
For every positive odd $y$,
$$
                (4/3)^k y B_k(y)=2N(H-1,k,y)-N(H,k,y).         \tag{2}
$$

Let $\mathcal Y_H$ be the odd $y$ in
$[3,2^{\lceil\sqrt H\rceil}]$ with $T^i y\ne y$ for
$1\le i\le H$. To form $S_H\subset\mathcal Y_H$ start
with an empty set and process $x=1,\ldots,H$ in order.
Take the first $t\le H$ with $D_t(x)=\lfloor\sqrt H\rfloor+1$,
skipping $x$ if none. Test $y=T^{t-1}x$, the site
**before** the last step. Add it if all of the following hold.

- $y\in\mathcal Y_H$ and no smaller positive start reaches
  $y$ at any date from zero through $H$. This includes
  starts which supplied no selection.
- The interval $[2^a,2^{a+1})$ containing $y$, with $a$
  integral, contains fewer than $a+1$ sites selected so far.
- For every site $w$ already selected and $0\le i\le H$,
  $T^i y\ne w$ and $T^i w\ne y$.

With empty maxima zero and $b_+=\max(b,0)$,
$$
 \begin{aligned}
 \lim_{k\to\infty}H\max_{y\in\mathcal Y_H}(B_k(y))_+
    &=2c\phi(1)\max_{C\in\mathcal E}\kappa_C,\\
 \lim_{k\to\infty}H\max_{y\in\mathcal Y_H}(-B_k(y))_+
    &=0,\\
 \lim_{k\to\infty}H\sum_{y\in S_H}B_k(y)
    &=2c\phi(1)\kappa .                                        \tag{3}
 \end{aligned}
$$

## What it says

$\Phi_k$ is the number of odd starts minus even starts
below the lifted cutoff, including equality. Each test
uses finitely many integers, since $U^k x\ge(3/2)^k x$.
At the scale $1/H$ only the downward jumps can persist
in this range. Vanishing of the scaled downward maximum
along any unbounded subsequence is equivalent to absence
of escape.

## What it does not give

A jump and the value of the cumulative discrepancy at its
cutoff can have different signs. The argument does not
force either $\kappa$ or the scaled maximum to vanish.
Sites returning by date $H$ are excluded from (3).

## What was on file and what is new

[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
compares successive odd counts with reciprocal weights and
a terminal parity sign. [[theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/_index|L15383]]
concerns crossings of product levels at periodic sites.
Here the atom of an ordinary count is taken at one exact
integer height. Its coefficient uses the correction product
before first entry and the parity of the start.

**The search behind "new".** On 2026-12-27 the ledger,
related theory, research, and companion claims were searched
for jumps, lifted heights, signed first arrivals, octave
discrepancies, and exact counts. The comparison is internal.
No outside literature search was made.

## Standing

Proved at tier 0. The statement and argument come from
working notes on moving first targets. The card author
(GPT-6) derived the proof, including the normalized count
comparison with a delay proportional to the starting log
and the product weights on the selected sites. The inputs
below were used at their recorded standing. No independent
verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the exhaustion of each component by sites of tilted
minima. [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive component densities.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the reciprocal sum on distinct paths by its elementary
estimate. [[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
gives the limiting product measures on escape.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
compares one class modulo three with the whole interval
after a delay.

## How to verify

In the [proof](_proof.md) check the odd argument in (2),
the weights in the comparison of counts, and the exclusion
of every earlier selected site. The [[theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/evidence/_index|finite checks]]
compare forward jumps with inverse counts and test the
normalized first-visit formula on the selected sets.

## Roadmap

The limits hold at the stated standing. A separate bound
on the downward jumps would be needed to rule out escape.
