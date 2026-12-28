---
name: theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types
desc: |
  On an orbit with distinct values the excursions out of
  [2^j,2^(j+1)), down and up together, number fewer than
  17.43*2^(hj), h=0.94995.... The count is at most 2^j/j^3 from
  j=642 and 2^j/j^4 from j=862, for any subfamily. Even the sum
  of the gaps of all down-windows obeys these bounds.
tags: []
sources: []
id: L14637
statement: |
  Let T(x)=(3x+1)/2 for odd x and x/2 for even x on the
  positive integers. Take the odd points of an orbit in
  Syracuse form, x->(3x+1)/2^v with v=v_2(3x+1), and put
  B_j=[2^j,2^(j+1)). An exit of level j is an odd point of
  the orbit in B_j whose Syracuse step leaves B_j. It is a
  down-exit if the step lands below 2^j and an up-exit if
  it lands at or above 2^(j+1). The window of an exit is the
  stretch of odd points after it up to the first return to
  B_j, or the whole remaining orbit if there is none. Its
  gap is the number of Syracuse steps from the exit to the
  return, or infinity. The windows of down-exits are the
  down-windows of L341. Fix a positive T-orbit with pairwise
  distinct values. Let Q_j be the number of its windows at
  level j over the whole orbit, of both exit types and all
  gaps. Put theta=log_3 2 and
  h=-theta log_2(theta)-(1-theta)log_2(1-theta)=0.9499555....
  (a) Q_j is at most the number V_j of times t with
  T^t(x_0) in B_j, where x_0 is the start. For every j>=0,
  Q_j<17.43*2^(hj) and Q_j<2^(0.94996 j+4.13).
  (b) Q_j<=2^j/j^3 for every j>=642, Q_j<=2^j/j^4 for every
  j>=862, and Q_j<=2^(0.9502 j) for every j>=16867.
  (c) The bounds in (a) and (b) hold for every subfamily of
  the windows at level j: one exit type, the gaps in any set,
  or any condition on the window. For 0<eps<=1 every subfamily
  has at most 2^j/j^(3+eps) members for every j>=862.
  (d) Hence the counts that L537 and L538 (i), (ii) assert
  hold. L537 bounds the corridor down-windows by
  2^(0.94996 j+O(log j)) and by 2^j/j^4 for j>=2311. Both
  bounds hold for every j>=862, whatever subfamily the word
  corridor names. L538 (i) bounds
  the windows of either exit type with gap above r(j)+1 by
  2^j/j^3 for 994<=j<=100000. This holds for every j>=642,
  whatever the function r is. L538 (ii) states the bound
  2^j/j^4 for j>=1279. It holds for all windows of both types
  for every j>=862.
  (e) In each window W count the odd points at most H after
  the exit up to and including the first return, or forever
  without a return. For H>0 the sum of these counts over all
  windows at level j is at most C* H^h, where
  C*=2(theta/(1-theta))^2/(1-3^(-h)). In particular the sum
  of the gaps of all down-windows is below 17.43*2^(hj) and
  satisfies the three numerical bounds in (b). So does the sum
  of the numbers of maximal consecutive segments in one dyadic
  block among the post-exit points of those down-windows.
  [map: T; odd points in Syracuse form]
status: proved
tier: 0
depends_on: [L341, L980, L14636]
created: 2026-12-24T09:53:53Z
updated: 2026-12-26T05:00:01Z
---

# theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/_proof|_proof]]: An exit determines its window and is one visit of the orbit to
the block, so windows are at most as numerous as visits. The
counts of visits in L980 and L14636 then give every bound.

[[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/evidence/_index|evidence/]]: Count exits, runs and visits at every level on finite segments of
distinct values, and show with two controls that repeated values
and pairs of windows escape the bound.

***

**On an orbit whose values are all distinct, the excursions out of the
block $[2^j,2^{j+1})$, down and up together, number at most
$2^j/j^4$ at every level $j\ge862$.**

## Statement

On the positive integers let $T(x)=(3x+1)/2$ for odd $x$ and $x/2$ for
even $x$. Take the odd points of an orbit in Syracuse form,
$x\mapsto(3x+1)/2^v$ with $v=v_2(3x+1)$, and put
$B_j=[2^j,2^{j+1})$. An *exit* of level $j$ is an odd point of the
orbit in $B_j$ whose Syracuse step leaves $B_j$. It is a *down-exit* if
the step lands below $2^j$, and an *up-exit* if it lands at or above
$2^{j+1}$. The *window* of an exit is the stretch of odd points after it
up to the first return to $B_j$, or the whole remaining orbit if there is
none. Its *gap* is the number of Syracuse steps from the exit to the
return, or infinity. The windows of down-exits are the down-windows of
L341.

Fix a positive $T$-orbit with pairwise distinct values and start
$x_0$. Let $Q_j$ be the number of its windows at level $j$ over the whole
orbit, of both exit types and all gaps. Put $\theta=\log_3 2$ and
$h=-\theta\log_2\theta-(1-\theta)\log_2(1-\theta)=0.9499555...$.

* **(a)** $Q_j$ is at most the number $V_j$ of times $t$ with
  $T^t(x_0)\in B_j$. For every $j\ge0$, $Q_j<17.43\cdot2^{hj}$ and
  $Q_j<2^{0.94996j+4.13}$.
* **(b)** $Q_j\le2^j/j^3$ for every $j\ge642$, $Q_j\le2^j/j^4$ for
  every $j\ge862$, and $Q_j\le2^{0.9502j}$ for every $j\ge16867$.
* **(c)** The bounds in (a) and (b) hold for every subfamily of the
  windows at level $j$: one exit type, the gaps in any set, or any
  condition on the window. For $0<\varepsilon\le1$ every subfamily has at
  most $2^j/j^{3+\varepsilon}$ members for every $j\ge862$.
* **(d)** Hence the counts that L537 and L538 (i), (ii) assert hold. L537
  bounds the corridor down-windows by $2^{0.94996j+O(\log j)}$ and by
  $2^j/j^4$ for $j\ge2311$. Both bounds hold for every $j\ge862$, whatever subfamily
  the word corridor names. L538 (i) bounds the windows of either exit type
  with gap above $r(j)+1$ by $2^j/j^3$ for $994\le j\le100000$. This
  holds for every $j\ge642$, whatever the function $r$ is. L538 (ii)
  states the bound $2^j/j^4$ for $j\ge1279$. It holds for all windows of
  both types for every $j\ge862$.
* **(e)** For $H>0$ let $g_H(W)$ count the odd points at most $H$ after
  the exit through the return, including the return. If there is no
  return, count through the rest of the orbit. For the windows at level
  $j$ of both types together,
  $$
       \sum_W g_H(W)\le C^*H^h,\qquad
       C^*=\frac{2(\theta/(1-\theta))^2}{1-3^{-h}}.
  $$
  In a down-window write $g(W)$ for its gap and $c(W)$ for the number
  of maximal consecutive segments in a single dyadic block among those
  $g(W)$ post-exit points. At each level
  $$
       \sum_{W\ {\rm down}} c(W)\le\sum_{W\ {\rm down}}g(W)
          <17.43\cdot 2^{hj}.
  $$
  Both sums satisfy all three bounds in (b).

## What it says

A window is named by its exit, and an exit is one visit of the orbit to
the block. So the windows are no more numerous than the visits, which
L980 and L14636 count. Neither the gap nor the word of the window matters.

An exit is also the last point of one run of consecutive odd points in the
block. So $Q_j$ is the number $R_j$ of such runs, and every bound here is a
bound on $R_j$. In particular $R_j\le2^j/j^3$ for $j\ge642$. For every fixed
$\varepsilon>0$ this gives the shape
$R_j=O(2^j/(j^2(\log j)^{1+\varepsilon}))$ that
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|the
page on chained runs]] asks for.

**[[theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/_index|L537]].**
The card asks for at most $2^{0.94996j+O(\log j)}\le2^j/j^4$ corridor
down-windows for every $j\ge2311$. Here the first bound holds at every
level with $4.13$ in place of the $O(\log j)$ term, and the second from
level $862$. The first is below the second from level $863$. That settles
the count at every level that the card names.
Two parts of its text remain. The phrase "exact-integer closure" has
no definition on the card and is not claimed here. The card says that the
residual reduces to the far band alone, but the count closes the far band
too. The shape $2^j/j^4$ below level $862$ is asserted neither there nor
here.

**[[theory/g2_divergence/div/L538_far_band_window_cap/_index|L538]].**
Clause (i) asks for at most $2^j/j^3$ windows of either exit type with gap
above $r(j)+1$ for $994\le j\le100000$. Clause (ii) asks for
$2^j/j^4$ from $j=1279$ and names no class of windows. Both counts hold
here for all windows of both types together, from $642$ and $862$ on and
at every later level. L341 defines no up-window, so the definition above
is the one used. The upper bound $2^{0.9502j}$ in (iii) holds from
level $16867$. No matching lower estimate can hold on such an orbit.
For every subfamily its count divided by $2^{0.9502j}$ is at most
$17.43\cdot2^{-(0.9502-h)j}\to0$. A literal asymptotic on every
distinct orbit would therefore exclude every such orbit. The definition
of $r(j)$ and the proposed routing of charges still need justification.

**[[theory/g2_divergence/div/L536_corridor_entrance_band_package/_index|L536]],
clause (v).** That clause speaks of an entrance band, a deep tail and a
middle-band wedge, bounded by quantities $\gamma^*$ and $W_F$ that the
card does not define. Read as lifetime counts on one orbit, all three
satisfy $2^j/j^{3+\varepsilon}$ with $0<\varepsilon\le1$ from level $862$
on, for every definition of the band edges. So the wedge is not a residual
of the count. Read as counts of confined words with no orbit given, the
clause does not follow from this claim. Clauses (i) to (iv) and (vi) are
not touched.

**The up-exit tail.**
[[research/g2_divergence/ks_mass_closing_composite_l565/doors/up_window_tail/_index|The
page on the up-exit windows past level $100000$]] asks for a bound on their
number with some exponent below one at all levels. Clause (a) is such a
bound.

## What it does not give

* No estimate for the full gap of an up-window. It can include points
  above the cutoff in (e), and the argument does not even imply a return.
  Nor does (e) control charges with unbounded multiplicity per visit.
* Nothing about L539. Its clause (a) counts chain-suffix visits, which no
  page defines, and no attachment to orbit times with a bounded
  multiplicity is on file. Its clause (c) carries a weight per window.
* None of the hypotheses of L565 on allocation, routing and dominance.
* No count over all odd starts in $B_j$. The census of L341 is of that
  kind, and the bound here uses one orbit with distinct values.
* The shapes $2^j/j^3$ and $2^j/j^4$ below levels $642$ and $862$.
* It excludes no divergent orbit.

## What was on file and what is new

L537 and L538 state the counts, are open, and give no proof of them. L341
(iii) bounds the down-windows of given gap and valuation sum by a census
of words. At the levels checked on
[[research/g2_divergence/ks_mass_closing_composite_l565/routes/st_free_charge_financing/_index|the
page on charges without Lemma ST]], that census does not reach the long
gaps. A neighboring research page,
[[research/g2_divergence/ks_mass_closing_composite_l565/routes/within_budget_transfer/_index|the
confined-walk route]], proposes the exponent $0.94996$ for the confined
windows and has no written proof.

[[theory/g2_divergence/div/L651_ks_ledger_power_saving/_index|L651 bounds
the number $R_j$ of runs of odd points in $B_j$ by the visits to $B_j$]].
On an orbit with distinct values $R_j=Q_j$, since each run ends in exactly
one exit. So the inequality $Q_j\le V_j$ is on file for the runs, and the
finite moments
$\sum_jj^mR_j2^{-j}$ of L651 already give $Q_j\le2^j/j^4$ at all large
$j$, with no level stated, and the census in its proof meets that shape
from $j=9690$. That census rests on L683.

[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706 bounds the
visits to $B_j$]] by $(j+3)2^{49j/50}$ for $j\ge98$, with
neither L683 nor L980. With $Q_j\le V_j$ it gives $2^j/j^3$ from $j=2224$
and $2^j/j^4$ from $j=2873$, so it covers all but the lowest levels in the
ranges of L537 and L538.
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000
bounds the values up to $2^k$ in a finite segment of distinct values by
$4\cdot2^{39k/40}$]]. In the same way it gives $2^j/j^3$ from $j=1370$ and
$2^j/j^4$ from $j=1857$, which contains the range of L537. No page found
in the search draws a count of the windows from either claim.

New here are the identification of the windows of both exit types with runs,
and so with visits, which puts the counts of L537 and L538 under the bounds
on visits; the bound of L980 for the windows at every level; and the levels
$642$ and $862$, which cover the ranges of L537 and L538 in full.
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000
compares the odd terms of an orbit with its maximal odd runs up to a time]],
at all levels together, and gives no count at one level.

**The search behind "new".** On 2026-12-24 the ledger, the research and
theory pages, the library's cards and the paper were searched for the
claims L537, L538, L980, L4706 and L651, for "down-window", "up-window",
"up-exit", "lifetime count", "far band", "middle-band", "wedge kill" and
"spray", for the run count `R_j`, and for `2^j/j^3`, `2^j/j^4`, `0.94996`
and `0.9502`. No page on the windows draws a count from L980, L4706 or
L6000. No search of the literature was run.

## Standing

Proved, tier 0, author-recorded. No independent verification record is
filed.

- **The source.** The statement and its argument come from a working text
  written by Claude Fable 5.2.
- **A second reader**, a separate session of Claude Opus (versions 5.5
  and 5.6) with a fresh context, was charged to refute that text.
- **Derived here.** The card's author, a separate session of Claude Opus
  (versions 5.5 and 5.6) that took no part in the text or its check,
  derived the proof for this page.
- **A reading of this page.** A further separate session of Claude Opus
  (versions 5.5 and 5.6) with a fresh context rederived each step of the
  proof and ran the evidence, before the card was filed. It is not a review
  under the verification rules.

Every reader named here is a language model working in its own context,
and none is a human reader. The working text is from Claude Fable 5.2 and
its readers are a different model. The card's author, the second reader and
the reader of this page are one model family in separate contexts. The
readings confer no tier.

**Dependency roles.**
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341 (tier 0)
supplies the definition of a down-window and its gap]]. None of its counts
or analytic clauses is used.
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980
(tier 0) supplies, in clause (b), the bound $V_j<17.43\cdot2^{hj}$ used in
(a)]].
[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_index|L14636
(tier 0) supplies the levels in its clause (a) and the count of attached
families in its clause (c)]], used in (a) to (d). It rests on L980 alone.
Clause (d) concludes counts that L537 and L538 assert. It writes them out
and uses neither claim, so neither is a dependency. No published theorem is
assumed.

## How to verify

In the [proof](_proof.md) check that an exit determines its window and that
an odd point has at most one exit type. Then compare the displays of L537
and L538 with (b). The
[[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/evidence/_index|evidence program]]
tests the attachment on finite segments and shows two cases where it fails.

## Roadmap

The claim works towards L537 and L538. Those cards stay open, and their
text can be compared with (d) and with the parts named above that remain.
A definition of the chain-suffix visits, with a bound on how many of them
share one orbit time, would decide whether the same argument reaches
L539 (a).
