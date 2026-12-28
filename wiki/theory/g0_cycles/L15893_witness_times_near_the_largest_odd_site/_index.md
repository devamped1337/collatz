---
name: theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site
desc: |
  In a short time window around the largest odd site,
  many distinct time differences have a pair with ratio
  near four and many disjoint terminal translates of a
  witnessing shape. Five rows through odd spread 4.264
  assume height bounds and a uniform exponential sum estimate.
tags: []
sources: []
id: L15893
statement: |
  Take F(x)=(3x+1)/2^e(x), e(x)=v_2(3x+1), on positive odd
  integers. Consider cycles of least period K tending to
  infinity with minimum m, maximum X, and A the sum of e
  over one lap. Fix 7/3<=beta<=3 and assume m=K^(beta+o(1))
  and limsup X/m<=S_0. Assume Bourgain's Theorem 4 (3.19)
  uniformly on smooth normalized real phases on [1/2,1] with
  common positive lower bounds on absolute derivatives of
  orders 2 through 4 and common upper bounds at every fixed
  order after subtracting constants. Write x_j for the site
  at odd date j from x_0=X. Use the dyadic lift ranks,
  rectangles, shapes, and witnesses of L15892. Set
  T=floor(K^(1-mu)). Use as terminal ranks the ranks in
  [0,K) of x_1 through x_T. For each row (S_0,mu,eta,g,a)
  below, eventually more than K^g distinct positive absolute
  differences of dates in [-T,T] have the following property.
  One shape of span at most K^(1-eta) has more than K^a
  pairwise disjoint translates among the terminal ranks.
  At their respective first backward mismatches within T
  steps, the same two positions with the same mark orientation
  witness a factor four. Their odd sites have the given time
  difference in [-T,T] and larger to smaller ratio
  4+O(K^(-eta)). Rows (4.20,.005,.006,.1908,.0053),
  (4.22,.003,.004,.1882,.0021), (4.24,.001,.002,.1892,.0060),
  (4.26,.0003,.0005,.1859,.00015),
  (4.264,.00003,.00005,.1857,.00008). [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L15883, L15892]
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/_proof|_proof]]: Group the ranks after the maximum into short arcs.
Shorten the code by the diameter saving, count shapes
across all groups, and stop each backward comparison
by parity at the maximum.

[[theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/evidence/_index|evidence/]]: Check the five localized exponent rows and the
correspondence between rank gaps and absolute time
differences for small coprime rotations.

***

**Under the stated assumptions, many different time
differences near the largest odd site have witnesses
whose odd sites have ratio close to four.**

## Statement

Use $F(x)=(3x+1)/2^{e(x)}$ on positive odd integers with
$e(x)=v_2(3x+1)$. Take cycles of least period $K\to\infty$,
minimum $m$, maximum $X$, and $A$ the sum of $e$ over
one lap. Fix $7/3\le\beta\le3$ and assume
$$
       m=K^{\beta+o(1)},\qquad \limsup X/m\le S_0 .
$$
Assume Bourgain's Theorem 4, (3.19), uniformly on smooth
normalized real phases on $[1/2,1]$ with common positive
lower bounds on the magnitudes of derivatives two through
four and common upper bounds in each fixed order after
subtracting constants.

Write $x_j$ for the site at odd date $j$ relative to
$x_0=X$. Put $T=\lfloor K^{1-\mu}\rfloor$. Take the
ranks of $x_1,\ldots,x_T$ in the octave $[4m,8m)$,
using the dyadic lifts and marks of
[[theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/_index|L15892]].
These are the terminal ranks. A rectangle is an equality
of the outer and inner label sums at four distinct
sorted ranks. Trace the ranks back in steps of $-A$
to the first failed equality.

In each row, eventually more than $K^g$ distinct positive
absolute differences of dates in $[-T,T]$ have the
following property. For each difference, one shape of
span at most $K^{1-\eta}$ has more than $K^a$ pairwise
disjoint terminal translates. At their respective first
mismatches within $T$ backward steps, the same two
positions on opposite sides have marks differing by a
factor four with the same orientation. Their odd sites
have the given time difference within $[-T,T]$ and
larger to smaller ratio $4+O(K^{-\eta})$.

| $S_0$ | $\mu$ | $\eta$ | $g$ | $a$ |
| ---: | ---: | ---: | ---: | ---: |
| 4.20 | .005 | .006 | .1908 | .0053 |
| 4.22 | .003 | .004 | .1882 | .0021 |
| 4.24 | .001 | .002 | .1892 | .0060 |
| 4.26 | .0003 | .0005 | .1859 | .00015 |
| 4.264 | .00003 | .00005 | .1857 | .00008 |

## What it says

Both time and rank are restricted. The time window is
centered on the actual maximum. The rank span controls
the relative error in the ratio of the two odd sites.
The absolute difference counts odd departures.

## What it does not give

The two witness sites need not include the maximum.
The disjointness refers to the terminal ranks and need
not persist between rectangles shifted back by different
amounts. The height bounds remain assumptions. These
counts give no exclusion of unrestricted cycles.

## What was on file and what is new

L15564(c) counts repeated differences and, at spread at
most four, rank separations. L15892 treats many gaps on
a rank selection of size $K^{1-o(1)}$. The present
selection has size only $K^{1-\mu+o(1)}$ and consists
of specified chronological successors. Shorter records
and a parity test at the maximum put the witnesses in
the required time window.

**The search behind "new".** On 2026-12-27 the targeted
comparison used the ledger, cycle theory and research,
the frontiers, and related claim drafts. It covered
witness gaps, first mismatch, mark ratio, and disjoint
translates. The parity separation results for shifts
of a shortcut word have a different conclusion. No
external literature priority search was made.

## Standing

Proved at tier 0 under the stated hypotheses. A GPT-6
working argument supplied the localization. A separate
GPT-6 reader independent of the writer and card author
checked the source argument, including the shortened
code and grouping. The GPT-6 card author derived the
group counts, time window, and transfer from rank gaps,
and checked the row comparisons. These readings confer
no independent verification tier.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** [[theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/_index|L15892]]
supplies the conventions and the proof estimates (1)–(7)
and (11), with the parameter bounds in Section 5. We
use its proof at positive $\eta$, since its conclusion
alone concerns a larger selection.
[[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_index|L15883(b)]]
counts shapes across all groups at $\kappa=0$ and
radius exponent $57/35$. This is the only use of
[[../library/bourgain_2017_decoupling_exponential_sums_riemann_zeta/theorem_4|Bourgain's Theorem 4]],
whose statement the library checked. Its uniformity
on the indicated families is assumed. The analytic
estimate is taken as an input.

## How to verify

Check the terminal diameter and the single shape count
in the [proof](_proof.md), then the parity of the other
three lifts when the least reaches $X$. The
[finite checks](evidence/_index.md) cover the exponent
comparisons and inversion of small rank rotations.

## Roadmap

The bounds locate necessary witnesses. It remains open
whether the local recurrence can sustain so many time
differences under the stated hypotheses.
