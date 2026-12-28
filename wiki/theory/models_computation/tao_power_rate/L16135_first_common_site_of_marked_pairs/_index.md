---
name: theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs
desc: |
  For the two products of marked rows, resolve a pair at
  its first common odd site. A sum-norm formula gives both
  odd dates and both shortcut durations. Adding the clocks
  cancels the resolved difference even with small residues.
  This leaves the mass of unresolved pairs undetermined.
tags: []
sources: []
id: L16135
statement: |
  Use positive shortcut T and its odd return U. At tilt
  1/16 mark each odd visit independently with probability
  1/2 at one, 1/8 at other heads and zero elsewhere as in
  L16021. Give odd x through 2^(12n) mass h_r(x) equal to
  1/x times the probability of mark r at odd date n from
  date zero. Take j=floor(n/512), k=floor(n/5), n>=512.
  For ordered products h_r times h_u at (r,u)=(j,j+2k)
  and (j+k,j+k), resolve a pair when the odd segments
  through date n intersect. Record the first such site v
  along the first path, its first odd dates s,t and shortcut
  durations L,M. In the first-visit tree of one, let d(v)
  be odd depth, F the limiting reciprocal mass of L16023,
  b=F(1), kappa=ln(4/3)/2. Set A(v)=F(v)^2 minus the sum
  of F(child)^2 over children with the loop omitted.
  A>=0 has total b^2. Put P_i(l)=binom(l,i-1)2^(-l-1)
  for integer l>=i-1 and zero otherwise. As n grows the
  resolved measure differs by o(1) in sum norm from
  A(v) P_r(n-d(v)-s) P_u(n-d(v)-t) P_(s+1)(L) P_(t+1)(M)
  on tree sites and nonnegative clocks, zero elsewhere.
  The resolved products have sum-norm difference tending
  to 2b^2, but their projections to (v,s+t,L+M,s mod m,
  L mod m') differ by o(1) for any positive m,m'=o(sqrt n).
  Unresolved masses tend to b(kappa-b) and zero respectively,
  the second exponentially. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L16020, L16021, L16023]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/_proof|_proof]]: Truncate at the first tilted minimum. Smooth the
shortcut duration at fixed odd count and subtract
the contribution of shared children before adding
the two clocks.

[[theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/evidence/_index|evidence/]]: Compare direct first meetings with the difference of
two weighted path counts. Test the zero-based trial
shift and the two successive clock convolutions.

***

**The two products have asymptotically disjoint odd-date
lags on resolved pairs. After adding the dates and the
durations separately, the resolved masses cancel in sum norm.**

## Statement

On positive integers let $T(2x)=x$, $T(2x+1)=3x+2$, and
let $U$ take an odd site to the next odd site. An odd
date counts applications of $U$. A shortcut duration
counts the corresponding applications of $T$. Use the
ordinary map and tilt $1/16$ of L16021. A head $v$ has
$2^{l/16}T^l v\ge v$ at every $l\ge0$. Independently mark
each odd visit with probability $1/2$ at one, $1/8$ at
all other heads, and zero elsewhere. Start at date zero.

For integers $n\ge512$ put $j=\lfloor n/512\rfloor$,
$k=\lfloor n/5\rfloor$. Give each odd $x\le2^{12n}$
weight $h_r(x)$ equal to $1/x$ times the probability
that the $r$th mark occurs at odd date $n$. Elsewhere
give zero weight. Form the ordered products
$h_r(x)h_u(y)$ for
$$
            (r,u)=(j,j+2k),\qquad (j+k,j+k).
$$
Resolve the pair if the two odd segments through date $n$
have a common site. Record the earliest such site $v$
on the first segment, its first dates $s,t$ on the two
segments, and the shortcut durations $L,M$ to those dates.
This convention works also on cycles. Use sum norm,
the sum of absolute masses.

On the odd first-visit tree of one write $d(v)$ for depth,
omitting the loop at one. Write $F(v)$ for the limiting
sum of reciprocals of descendants at distance $i$ as
$i\to\infty$, $b=F(1)$, $\kappa=\ln(4/3)/2$. Put
$$
 A(v)=F(v)^2-\sum_{Uw=v,\ w>1}F(w)^2,\qquad
 P_i(l)=\binom{l}{i-1}2^{-l-1}\quad(l\ge i-1)
$$
for $i\ge1$, extending $P_i$ by zero below its support.

Then $A\ge0$ and $\sum_v A(v)=b^2$. For either product
the resolved measure differs by $o(1)$ in sum norm from
$$
   A(v)P_r(n-d(v)-s)P_u(n-d(v)-t)
             P_{s+1}(L)P_{t+1}(M)                              \tag{1}
$$
on nonnegative integer clocks and tree sites, zero elsewhere.
The sum norm of the difference of the two resolved measures
tends to $2b^2$. On projecting to
$$
                 (v,s+t,L+M,s\bmod m,L\bmod m')                 \tag{2}
$$
it tends to zero for any positive integers $m,m'=o(\sqrt n)$.
Unresolved masses tend respectively to $b(\kappa-b)$ and
zero, the second exponentially.

## What it says

Even a partition using the exact common site, both sums,
and the small residues in (2) cannot retain a limiting
negative contribution from resolved pairs. At the separate
dates the mixed product places its mass near $s-t=4k$,
and the square near zero.

## What it does not give

The limiting unresolved mass might vanish. No sign of
the finite determinant or nontrivial upper bound on
$\kappa-b$ follows here.

## Comparison

[[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|L15411]]
and [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412]]
treat translates of one random start. Here the two starts
have independent reciprocal weights with separate mark
numbers. The scalar limit of L16021 is resolved by first
site, two dates, and two durations.

## Standing

Proved, tier 0. A working text supplied the first intersection
decomposition, the estimate above a large minimum, and the
two clock projections. The GPT-6 card author read these
arguments and derived the proof here including truncation
of the hitting rows and the separate-clock norm limit.
The estimates below are taken as inputs. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
gives summability over heads, the bounded strict columns,
and the signed row estimate at tilt $1/16$.
[[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_index|L16021 (4)]]
gives the total limits of the marked rows.
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023]]
gives convergence to $F$ in sum norm at each fixed level
and conservation at each site. All three inputs are
author-recorded.

## How to verify

In the [proof](_proof.md) check why the common-site
depth is tight, why the two duration shifts from a
shared child disappear, and which translation preserves
each sum. The [[theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/evidence/_index|finite checks]]
compare first intersections with the subtraction rule
and both convolution identities by exact arithmetic.

## Roadmap

The law describes resolved pairs. To force convergence
from the scalar limit one would still need to exclude a
positive limiting unresolved mass.
