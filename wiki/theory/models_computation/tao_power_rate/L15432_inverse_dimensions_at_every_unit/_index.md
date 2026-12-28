---
name: theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit
desc: |
  A bound on inverse words with a lower bound on the gain
  at every prefix gives the exact count exponent beyond one
  half. It also gives dimensions in the binary metric and
  after projection to real offsets at every ternary unit.
  The estimate above half requires a prefix condition.
tags: []
sources: []
id: L15432
statement: |
  Use inverse moves Y -> 2Y and Y -> (2Y-1)/3 on ternary
  integers. Write k_i for the second move count through i,
  theta=log_2 3, z(p)=1-theta p, f(p)=H_2(p)-theta p with
  binary entropy. Take (P,rho)=(.50616,.539), (.509712,.5427)
  or (.51111,.543). The last two ranges use the rational
  Subspace Theorem at infinity, two and three. The last
  also uses the order-six certificate in L14098. At every
  address, summing W_p=(3p)^k_n (1-p)^(n-k_n) over words
  with k_i<=rho i throughout costs 2^o(n) at most for
  0<p<=P. For 1/2<=p<=P one can include exp(t Z_p) for
  |t|<=10^-9 at cost exp(O_l(t^2 n)+o(n)), Z_p a sum of
  fixed length-l pattern indicators centered at independent
  bias p with deterministic coefficients in [-1,1].
  At every ternary unit, with k_n/n=p in a compact subset
  of (0,P], the count is 2^(n f(p)+o(n)) and any fixed
  linear deviation of Z_p has exponentially small fraction.
  At each unit, paths with limiting frequency 0<u<=P have
  binary Hausdorff and packing dimension f(u). At any one
  address real offset projection multiplies both dimensions
  by 1/z(u) on any set of common limiting frequency
  0<=u<1/theta. At a unit the real closure of finite offsets
  with k_i<=ui for all i has Hausdorff and box dimensions
  f(u)/z(u) for 0<u<=1/2, with uniform covering exponent.
  [map: inverse]
status: proved
tier: 0
depends_on: [L13886, L14098, L14301, L15041, L15430]
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/_proof|_proof]]: Two successive partitions control arbitrary changes of
frequency inside a word. Parity counts on a short prefix
suffice in the first range. Four-point counts on several
windows give two further ranges.

[[theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/evidence/_index|evidence/]]: Rational bounds on the three scalar certificates and direct
counts of four-point configurations in short parity windows.

[[theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/four_point|four_point]]: At a common endpoint, projections onto short parity windows
distinguish the sources. Four-point counts bound the number
of words with prescribed counts, using the rational
Subspace Theorem at infinity, two, and three.

***

**At each unit the frequency dimension through $0.51111$
holds without a prescribed rate of convergence.**

## Statement

From $Y\in\mathbb Z_3$ use inverse steps $0,1$ given by
$Y\mapsto 2Y$ and $Y\mapsto(2Y-1)/3$, whenever the result
is ternary integral. Write $Y_i$ for the state after $i$
steps, $e_i$ for bit $i$ starting at one, $k_i$ for the
number of ones through $i$. Use
$$
 \begin{aligned}
 \theta&=\log_2 3,\quad r=1/\theta,\quad
 z(v)=1-\theta v,\quad f(v)=H_2(v)-\theta v,\\
 a_i&=i-\theta k_i,\qquad
 U_i=\tfrac13\sum_{j\le i}e_j2^{-a_j}.
 \end{aligned}
$$
Here $H_2$ is binary entropy in bits and $U_i$ is the real
offset. Call $Y$ a unit when $3\nmid Y$.

Take one row in the following table, with $\sigma=z(\rho)$.

| $P$ | $\rho$ | Additional input for the weighted upper bound |
| --- | --- | --- |
| $0.50616$ | $0.539$ | None |
| $0.509712$ | $0.5427$ | Rational Subspace Theorem |
| $0.51111$ | $0.543$ | Rational Subspace Theorem and an order-six inequality |

### Finite counts

A word is guarded when $k_i\le\rho i$ at every date,
equivalently $a_i\ge\sigma i$. For $0<p\le P$ and any
address the sum of
$$
              W_p=(3p)^{k_n}(1-p)^{n-k_n}
$$
on the length-$n$ guarded words is at most $2^{o(n)}$
uniformly. Take any fixed binary pattern of length $l$.
Write $Z_p$ for a sum of its occurrence indicators at all
starts where the pattern fits, each centered by its mean
for independent bits of bias $p$ and multiplied by an
arbitrary deterministic coefficient in $[-1,1]$.
For $1/2\le p\le P$, $|t|\le10^{-9}$ we have uniformly
$$
              \sum W_p\exp(tZ_p)
                 \le \exp(O_l(t^2n)+o(n))
$$
under the same guard.

At a unit with $k_n/n=p$ in any compact subset of $(0,P]$
the number of guarded words is $2^{nf(p)+o(n)}$. One may
also require all states to be units, the last bit to be
one and $U_n$ at most any fixed positive constant. For
positive integer $Y$ prime to three one may further require
$Y_i>2^{\sigma i}Y$ at all positive dates. Under the uniform
law on any of these sets, $|Z_p|\ge\eta n$ has exponentially
small probability for each fixed $\eta>0$. In particular the
pattern frequencies on all intervals of any fixed positive
fractional length agree with the independent probabilities
within any fixed tolerance except on an exponentially small
fraction of paths. The assertions are uniform in the unit.

### Infinite paths

Use the binary prefix metric with distance $2^{-j}$ at
common prefix length $j$. For each ternary unit, the paths
with $k_i/i\to u$, $0<u\le P$, have Hausdorff and packing
dimension $f(u)$. One may require unit states throughout
and $U_\infty$ at most any fixed positive constant.
For finite words with $\max_{i\le n}|k_i-ui|\le D_n$,
$D_n=o(n)$ prescribed, the uniform upper count at any
address is $2^{nf(u)+o(n)}$. This also holds at $u=0$.

For each $1/2<u<r$ both binary dimensions at limiting
frequency $u$ are strictly below $z(u)$. At each address
paths with $\limsup k_i/i\ge r$ have Hausdorff dimension
zero. Those with a true limiting frequency at least $r$
also have packing dimension zero.

### Real offsets

On **any subset** $S$ of paths at one address with a
common limiting frequency $0\le u<r$, real offsets satisfy
$$
         \dim\{U_\infty(e):e\in S\}=\dim(S)/z(u)
$$
for Hausdorff and packing dimensions. In particular the
value at each unit for $0<u\le P$ on the full frequency set,
or with the restrictions above, is $f(u)/z(u)$.

At each unit let $E_u(Y)$ be the real closure of all
finite offsets with $k_i\le ui$ at every prefix.
For $0<u<r$ put
$$
 D(u)=
 \begin{cases}
       f(u)/z(u)&u\le1/2,\\
       1&u>1/2 .
 \end{cases}
$$
The Hausdorff and both box dimensions of $E_u(Y)$ equal
$D(u)$. The logarithm to base two of the number of intervals
of length $2^{-H}$ needed to cover it is $H D(u)+o(H)$
uniformly in the unit at fixed $u$.

## What it says

The finite weighted estimate allows deviations of linear
size from the final frequency. In the infinite result,
positive drift at the selected tilt lets one count
suffixes satisfying the prefix condition even when the
whole path violates it. The upper bound $k_i\le ui$ and
the limit $k_i/i\to u$ describe different sections. For
$1/2<u\le P$ the former has real dimension one while the
latter has real dimension $f(u)/z(u)<1$.

## What it does not give

The finite estimates above half use a bound at every prefix.
A restriction just on the total count would leave the
intermediate excess unrestricted. The result supplies
neither an upper bound $f(u)$ on the whole range where it
is positive nor a bound on the frequency of every path at
an exceptional address. No rate of convergence in the
dimension formulas is asserted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]]
gives a lower bound at every unit, equality at almost every
unit and equality for bounded discrepancy at every unit.
The upper bound here permits arbitrary convergence to the
given frequency in the indicated range. It uses a count
estimate allowing larger variations than a prescribed
sublinear discrepancy. The section at $u=1/2$ already has
a sharper measure estimate in
[[theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_index|L14095]].
The argument here treats the full interval below $1/2$.

[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
controls weighted inverse levels at typical addresses and
over extrema. The present weighted sum concerns each
address after imposing a prefix condition. Two partitions
isolate blocks on which parity lifting or several observed
windows can save a fixed exponential factor.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for binary
prefix dimension, bounded discrepancy, inverse sections,
weighted levels, strict arrivals, and prescribed profiles.
The comparison is with the corpus. It makes no claim of
outside priority.

## Standing

Recorded at tier 0. Astra writers developed the one-sided
estimate, real section argument, and two successive
partitions. A separate Astra reader examined the earlier
arguments and developed the estimate with four-point
counts, the order-six extension, and the dimension comparison
for subsets. The author combined the partitions with the
order-seven estimate, derived the pattern bounds, checked
the three sets of parameters, and wrote out the proofs.
A further Astra reader examined the order-six argument.
No independent verification record is filed.

**Dependency roles.** The largest-mass inequality of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
handles runs of entries with bounded counts.
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]] gives the estimates at and
below half, the lower construction, and the positive-slope
bound used for the strict comparison with $z(u)$.
[[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]]
supplies the binary lower bound and the finite blocks for
the real section.

Only the last two rows of the table use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Its statement has been checked against the source in the
library. Its proof is imported. We use fixed dimension at
least two and fixed independent systems at infinity, two,
and three. Only the last row uses the plane reduction of
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
and the order-six vector inequality (2) from
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
The latter input is computational.

## How to verify

Check the two suffix rules and the handling of a final
fragment in the [proof](_proof.md). In the
[four-point argument](four_point.md) check the widths at
retained starts, the two-adic bound after merging groups,
and the two applications of Hölder. The
[rational checks](evidence/_index.md) certify the affine
inequalities. The order-six vector has its own
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|integer checks]].
For the dimensions distinguish the cut at the minimum from
the last crossing used to cover a real section.

## Roadmap

One further question is how far the weighted estimate
extends when a single positive slope is required throughout
the bias range. The estimates here do not determine the
optimal slope at any particular bias above half.
