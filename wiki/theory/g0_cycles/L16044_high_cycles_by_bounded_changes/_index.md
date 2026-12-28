---
name: theory/g0_cycles/L16044_high_cycles_by_bounded_changes
desc: |
  A unit increase of selected odd shortcut images suffices
  for arbitrarily high cycles. Inside one octave the logarithm
  of the necessary correction cap has order odd period divided
  by the number of changed cycle sites, along upper convergents.
  Matching examples preserve prescribed finite inverse data.
tags: []
sources: []
id: L16044
statement: |
  Let T halve positive evens and send odd x to (3x+1)/2.
  Let W halve evens and send odd x to (3x+c_x)/2 with odd
  integral c_x and positive images. A changed site has c_x
  different from one. Put theta=log_2 3.
  (a) For each sufficiently large Y and each b=1,2,3 there
  is a W with changes only on one cycle, each adding b to
  T(x), including at least one change at a site prime to
  three. Every cycle site is at least Y on this cycle.
  Its largest odd site is respectively
  O(Y^(1+(theta-1)/theta)), O(Y^(1+(2-theta)(theta-1)/theta)),
  or below 62Y. The odd branch is strictly increasing for
  b=1,2. At b=2 every odd image keeps its parity and is
  prime to three. At b=3 every odd image keeps its class
  modulo three. The least periods of these cycles tend to
  infinity with Y.
  (b) Consider any W cycle of least odd-return period q
  with all odd sites in [m,2m), m the least odd site,
  all on-cycle c_x positive, maximum C, and 1<=r<=q
  changed odd cycle sites. Put L=1+floor(log_3 m). Then
  q<=(r+1)L+1. Assuming L14700(a) on its stated inputs,
  ln C >> q/r uniformly, and C >> 3^(q/2) q^(-79/19)
  when r=1.
  (c) Fix D>=1. For all sufficiently large coprime p,q
  with 0<p-q theta<1/q, and every 1<=r<=q, cycles as
  in (b) exist with shortcut period p, m >> q^2 and
  C<=1+4 B 3^ceil(q/r), B=2^(3D+1) 3^(2D+1). The map
  uses exactly r disjoint transpositions of T outputs at
  odd inputs, one on-cycle input per pair. Every odd image
  exceeds its input. The two maps agree modulo 6^D at all
  dates 0 through 2D from every start. At every root they
  admit exactly the same inverse parity words through D
  shortcuts and, for odd roots, the same inverse gap lists
  through D odd returns with multiplicities. For odd roots
  below m/2^(2D) the latter trees agree in all integer labels
  as well. [map: positive shortcut T with changed odd outputs]
status: proved
tier: 0
depends_on: [L14700]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16044_high_cycles_by_bounded_changes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16044_high_cycles_by_bounded_changes/_proof|_proof]]: Confine three controlled walks and extract simple cycles.
Count correction words by folding each step into one octave.
Round a rational cycle in blocks and fit each swap below
the next larger cycle site.

[[theory/g0_cycles/L16044_high_cycles_by_bounded_changes/evidence/_index|evidence/]]: Exhaust the small valuations in the increment-two control.
Replay three one-change cycles and balanced cycles with
varying numbers of disjoint swaps and inverse depths.

***

**A change of just one in selected shortcut images can create
a cycle above any floor. Confine the odd sites to one octave
and the number of changed sites becomes essential.**

## Statement

On the positive integers let $T$ halve evens and send odds
to $(3x+1)/2$. Keep halving evens but allow
$W(x)=(3x+c_x)/2$ on odds with odd integral $c_x$ giving
positive images. A change means $c_x\ne1$. Call a site
prime to three a unit. Write $\theta=\log_2 3$. A gap
is the number of shortcut steps from an odd site to the
next odd site.

**(a) Small increments.** For each sufficiently large $Y$
and each $b=1,2,3$, there is a map whose changes are all on
one cycle and all add $b$ to $T(x)$. At least one change is
at a unit. Every site on that cycle is at least $Y$, and
the largest odd site has the following bounds.

* For $b=1$ it is $O(Y^{1+(\theta-1)/\theta})$.
* For $b=2$ it is $O(Y^{1+(2-\theta)(\theta-1)/\theta})$.
* For $b=3$ it is below $62Y$.

For $b=1,2$ the odd branch is strictly increasing. At $b=2$
all odd images keep their parity and are units. At $b=3$
all odd images keep their residue modulo three. The least
periods of the constructed cycles tend to infinity with $Y$.

**(b) Cost in one octave.** Consider any cycle with $q$
odd sites in a least lap, all in $[m,2m)$ where $m$ is
the least odd site. Suppose its odd corrections $c_x$
are positive with maximum $C$ and exactly $r\ge1$ changes.
For $L=1+\lfloor\log_3 m\rfloor$,
$$
                    q\le(r+1)L+1 .
$$
Assuming L14700(a) on its stated inputs, uniformly in these
parameters,
$$
             \ln C\gg q/r,\qquad
             C\gg3^{q/2}q^{-79/19}\quad(r=1).
$$

**(c) Realization with inverse counts.** Fix an integer $D\ge1$.
For every sufficiently large coprime pair $p,q$ with
$0<p-q\theta<1/q$ and every $1\le r\le q$, a cycle as in
(b) exists with least shortcut period $p$,
$$
 m\gg q^2,\qquad C\le1+4B3^{\lceil q/r\rceil},
 \qquad B=2^{3D+1}3^{2D+1}.
$$
The map uses exactly $r$ disjoint swaps of $T$ outputs at
odd inputs, one cycle input per pair. Every odd image exceeds
its input. At dates zero through $2D$ the two maps agree
modulo $6^D$ from every start. At every root the same inverse
parity words occur through $D$ shortcuts, and at every odd
root the same inverse gap lists occur through $D$ odd returns,
including multiplicities. At odd roots below $m/2^{2D}$
the latter trees also agree in all integer labels.

## What it says

For fixed $D$, (b) and (c) give matching orders for $\ln C$
along upper convergents of $\theta$, even with the inverse
tests in (c). One on-cycle change requires an exponentially
large cap there. Changing a fixed positive fraction permits
a bounded cap. The choices in (a) are the least positive
integer increment, the least one preserving parity and unit
images, and the least one preserving the original class
modulo three, respectively.

## What it does not give

Part (a) allows the number of changes to grow. It gives
upper bounds on height, with no optimality assertion.
Part (b) leaves open a bounded single change for high
cycles of unrestricted spread. In (c) off-cycle partners
have negative corrections, and the tested depth is fixed
before the cap. No construction gives an additional cycle
of the exact shortcut.

## What was on file and what is new

[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485]]
excludes small odd spread for the exact rule on its stated
inputs.
[[theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/_index|L14359]]
tests adjacent swaps of a prescribed gap schedule while
retaining the exact rule.
[[theory/models_computation/tao_power_rate/L15321_sparse_exchanges_preserving_defect_sums/_index|L15321]]
creates a high cycle by sparse exchanges with small relative
errors and additional cancellations. Here absolute increments,
on-cycle support, and the cost in one octave are controlled
in separate constructions.

**The search behind "new".** The internal comparison used
the claim lists and related pages on high cycles, altered
odd outputs, changes of gaps, bounded displacements, and
odd spread. No outside priority search was made.

## Standing

Author-recorded at tier 0. The control walks, one-octave
count, and balanced rounding come from working texts by
research writers. The GPT-6 card author rederived these
arguments and proved partner separation uniformly in the
number of changes by retaining the departing site's own
correction. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
is used as stated, including its finite and published inputs,
only for the two cap lower bounds. The [finite computation](evidence/_index.md)
supplies a cover in the $b=2$ construction.

## How to verify

In the [proof](_proof.md) check the forced unit change
before extracting a simple cycle. Repeat the finite
contraction test and verify the separate large-valuation
case. For the cost bound check injectivity with each
prescribed correction. For the construction check the two
directions of residue propagation and compare each partner
with all larger cycle sites.

## Roadmap

The folding count uses the unique representative of
a binary logarithmic phase in one octave. Larger bands
allow several representatives and need a different argument.
