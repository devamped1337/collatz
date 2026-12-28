---
name: theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits
desc: |
  Match the first-visit corrections of two targets with
  disjoint visitor sets. If the normalized multiplier
  uses only two and three, one multiplier covers a
  fraction of order 1/N for fixed targets.
tags: []
sources: []
id: L15784
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, two and three. Take T(2a)=a, T(2a+1)=3a+2
  on positive integers, J_t the number of odd departures
  before t and X=2^N for positive integral N. Fix positive
  odd y,z prime to three. At the first visit to y at time
  t>=0 put D_y(x)=x 3^J_t/(2^t y), and likewise for z.
  Take starts x<=X first visiting y by 5N with
  T^(t-b)x>2^(b/16)y for every integer 1<=b<=t, and
  starts w<=X first visiting z by 6N. For integer K match
  if (y/z)2^K D_y(x)/D_z(w) is an integral power of 4/3.
  Let Q_N be the maximum over K of the fraction of the
  first list with at least one match, allowing reuse.
  (a) For disjoint visitor sets each K gives O(X/N)
  ordered pairs even without deadlines. Uniformly for
  large N>=2 log_2 y, Q_N=O(y/N), with absolute constants.
  (b) For fixed disjoint targets, for all sufficiently
  large N some K of size O(sqrt N) in absolute value
  gives at least c(y,z) X/N pairs with w=3x within the
  deadlines, c(y,z)>0. Thus Q_N has order 1/N.
  (c) For z=1 and fixed y, Q_N is eventually one if y
  reaches one and tends to zero otherwise. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14134, L14135, L14158, L14174, L14401, L15783]
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/_proof|_proof]]: Restore exact parity counts before testing a clock
difference on two fresh starts. On one ray, delay the
comparison until the remaining scales separate.

[[theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/evidence/_index|evidence/]]: Compare exact products with the count formula on two
disjoint targets. Test every suffix split and check
whether count ties occur at distinct sites.

***

**A single exact multiplier covers a fraction of order
$1/N$ for fixed targets with disjoint visitor sets** when
the first visit on the first list is strict and the
normalized multiplier uses only two and three.

## Statement

Assume the finite-place rational Subspace Theorem at
$\infty,2,3$. Use $T(2a)=a$, $T(2a+1)=3a+2$ on positive
integers. Let $J_t(x)$ count odd departures before $t$.
For a target $y$ write $P(y)$ for all positive integers
ever visiting $y$. At the first visit from $x$, at time
$t=t_y(x)\ge0$, define
$$
                 D_y(x)=\frac{x3^{J_t(x)}}{2^t y}.
$$
Use the same definitions for $z$. Let $y,z$ be positive
odd integers prime to three, $N$ a positive integer and
$X=2^N$. Form the two lists
$$
 \begin{aligned}
 A&=\{x\le X:x\in P(y),\ t=t_y(x)\le5N,\
          T^{t-b}x>2^{b/16}y\ (1\le b\le t)\},\\
 B&=\{w\le X:w\in P(z),\ t_z(w)\le6N\}.
 \end{aligned}
$$
Here $b$ ranges over integers. Allow one multiplier
$\lambda>0$ with $\lambda z/y\in2^{\mathbb Z}3^{\mathbb Z}$.
Modulo powers of $4/3$ this gives one integer $K$.
A match at that index means
$$
          \frac{y}{z}\,2^K\frac{D_y(x)}{D_z(w)}
                       \in(4/3)^{\mathbb Z}.
$$
For nonempty $A$ let $Q_N$ be the maximum over $K$ of
the fraction of $A$ matched to at least one member of
$B$. A witness $w$ may serve many first entries.

**(a)** Suppose $P(y)\cap P(z)=\varnothing$. For large
$N$ each $K$ gives $O(X/N)$ ordered pairs, even if
both deadlines are dropped. With the stated deadlines,
for large $N\ge2\log_2 y$, the first list is nonempty
and $Q_N\ll y/N$. The constants are absolute.

**(b)** For fixed $y,z$ as in (a) and all sufficiently
large $N$, some $|K|\ll\sqrt N$ gives $\gg_{y,z} X/N$
pairs within the deadlines with $w=3x$. Thus
$Q_N\asymp_{y,z}1/N$.

**(c)** For $z=1$ and fixed $y$, if $y$ reaches one
then $Q_N=1$ eventually. Otherwise $Q_N\to0$.

## What it says

Disjointness is equivalent to neither target visiting
the other. Their paths may still meet. For example,
$85$ and $5$ both reach one without visiting each
other. The upper bound counts all matching pairs.
The lower bound already holds with distinct witnesses.

## What it does not give

The lower bound chooses the index separately at each
size. The result gives no matching lower bound at
every prescribed index and no gain for general
multipliers or positive tolerances. It does not
exclude a missed target or resolve convergence.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
estimates the lengths of neighborhoods of correction
sets. [[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]]
studies the closure of errors modulo a lap. Here a
match depends on an exact rational ratio of two starts.
L15783 gives $O(y/\sqrt N)$ coverage
with a general multiplier at relative tolerance
$2^{-N}/N^2$. In the exact restricted case, agreement
of the adjusted counts gives identical starts after
resampling. Excluding them saves another factor
$N^{-1/2}$. The ratio $w/x=3$ gives the matching lower bound.

**The search behind "new".** The internal search on
27 December 2026 covered first-visit corrections,
stopped clock differences and permanent disagreement
in the statement register and related proofs. This
comparison makes no external priority claim.

## Standing

Proved at tier 0 under the stated inputs, recorded by
Plasma AI. *One rotation on ratios supported at two and
three* gives the reduction to rays. The separate source
reading *Exact rotations on ratios supported at two
and three* checks that argument and supplies the
comparison without logarithmic losses, assuming the
continuous clock estimate. *Matching strict visitors
on one rotation* supplies the lower construction.
The source reading relies on the strictness transfer
there. Its model is undocumented and the reading does
not cover the present text.

The card author (GPT-6) reconstructed the argument,
using a fixed number of cuts and two moments of the
gap. The inputs below are used at tier 0 for the
listed claims, with the paper estimates taken as given.
No formal verification is claimed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the exact count comparison,
the lower bound on one ray and the transfer of strictness
from the working proofs at the stated inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/_index|L15783(a)]]
gives the bound on a clock difference for distinct
labels on one common real argument.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]],
proof (8), supplies the low frequency estimate.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls changes of input and survival of the count gap.
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
gives strict arrivals at modulus one.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
supplies the tilted minimum argument and finite label
limits. We use the uniform upper count of strict arrivals
in Part IV of the paper, `strict_uniform_upper`.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
identifies the pair cutoff and separated scales estimates
from Part II used in the lower bound, `pair_law_cutoff`
and `lem_separated_scales`.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
supplies positive visitor mass, compact correction bounds
and concentration of the first visit time.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/_proof|proof]]
check the sign of the second suffix clock, the use of
the exact counts before resampling, and the clock
and strictness requirements across the delay. The
[[theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/evidence/_index|finite checks]]
compare the index formula with rational products.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/evidence/main.py
~~~

## Roadmap

For $z=1$, can one prove $\limsup_N N Q_N=\infty$
for each fixed odd $y$ prime to three? By (a) and (c)
this would give convergence of every positive orbit
to the cycle through one. Part (b) alone allows
$N Q_N$ to stay bounded.
