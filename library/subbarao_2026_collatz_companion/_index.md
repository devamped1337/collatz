---
name: subbarao_2026_collatz_companion
title: "Subbarao (2026), Ram Calculus and the Collatz Problem"
desc: |
  Muralidhara Subbarao studies signed cycles, paths made of
  two expanding blocks, inverse mass, and first meetings.
  The companion gives a return time obstruction and explicit
  finite tests of four meetings after several rises.
tags: []
sources: []
license: unstated
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T04:22:10Z
---

# Subbarao (2026), Ram Calculus and the Collatz Problem

[[_index|..]]

[[subbarao_2026_collatz_companion/equation_17_1|equation_17_1]]: Subbarao compares two maxima of entrance weights with
the least odd unit that fails to reach one inside the box.

[[subbarao_2026_collatz_companion/lemma_12_3|lemma_12_3]]: Integer sign changes single out the pairs x and 8x+1
on cycles of small odd spread.

[[subbarao_2026_collatz_companion/proposition_12_2|proposition_12_2]]: Muralidhara Subbarao counts paths with two zero
endpoints to bound a weighted displacement and
the ratio of the least site to the balance height.

[[subbarao_2026_collatz_companion/proposition_15_2|proposition_15_2]]: Subbarao turns signed differences into a positive distribution
by summing to the first selected site and correcting for the
next return. Its undiscounted mass measures every component.

[[subbarao_2026_collatz_companion/proposition_16_1|proposition_16_1]]: On finite domains closed under moves from unselected sites,
the entire incoming mass can be evaluated by subtraction.
Its distribution at the first selected site converges in norm.

[[subbarao_2026_collatz_companion/proposition_2_1|proposition_2_1]]: Subbarao’s odd run obstructs uniformly short return rules.
It also gives the initial rise in a count of long delays.

[[subbarao_2026_collatz_companion/proposition_5_4|proposition_5_4]]: The graph of shortcut steps with both ends between −9,464
and 9,464 has five cycles. The least absolute value on any
other putative cycle would drop or exit within 59 steps.

[[subbarao_2026_collatz_companion/proposition_7_1|proposition_7_1]]: Subbarao bounds the least start at a later depth by
counting all admissible starts in a finite interval.
The resulting criterion is for the two expanding blocks.

[[subbarao_2026_collatz_companion/proposition_9_3|proposition_9_3]]: A path from below an interval must leave several distinct
starts in it. Subbarao converts a shortage there into
a lower bound on the least possible start.

[[subbarao_2026_collatz_companion/section_11_4|section_11_4]]: Subbarao's selection rule discards pairs of a row and
a root. A spacing argument bounds the cost of the
discarded pairs even when some intermediate steps fail.

[[subbarao_2026_collatz_companion/section_15_2|section_15_2]]: A bounded subsequence from above is equivalent to a finite
sum of discounted masses over the successive returns to
Subbarao's selected sites.

[[subbarao_2026_collatz_companion/section_21_1|section_21_1]]: Two examples have their first meeting with a smaller
start coprime to six on the third rise, with two different
choices of last parent.

[[subbarao_2026_collatz_companion/section_22_3|section_22_3]]: First contact occurs on the fifth rise. Among visitors
coprime to six, a time cutoff or an odd peak cutoff suffices
for uniqueness of the competing start.

[[subbarao_2026_collatz_companion/section_22_4|section_22_4]]: An optimal fourth-rise visit has a unique fastest start and a
second peak minimizer. The earlier-site and side-site tests
cover all paths satisfying either of two bounds.

[[subbarao_2026_collatz_companion/section_7_3|section_7_3]]: The count of two-block paths through depth 73 and the
distinction between a minimum and a surviving witness.

[[subbarao_2026_collatz_companion/theorem_12_4|theorem_12_4]]: A common count of two inverse histories constrains the
number of aligned shifts at odd spread below ten.

[[subbarao_2026_collatz_companion/theorem_16_2|theorem_16_2]]: Subbarao calculates the surviving mass through a window
of dates proportional to the logarithm of the cutoff.

[[subbarao_2026_collatz_companion/theorem_18_3|theorem_18_3]]: For odd boxes of height 3^N, Subbarao obtains long delays
before a smaller eligible orbit can reach the path of the
least eligible start unresolved in the box.

[[subbarao_2026_collatz_companion/theorem_5_3|theorem_5_3]]: The largest absolute value on a mixed rational cycle is at most
six times the denominator times the square of the longest block
length, plus that length.

[[subbarao_2026_collatz_companion/theorem_5_5|theorem_5_5]]: With slopes on one side of the critical slope, each block
may use its own rounding rule. The possible integer returns
are powers of six specified words.

***

## Source and access

Muralidhara Subbarao, *Ram Calculus and the Collatz Problem.
A research companion to the Plasma project*, collection through
v52, December 2026, 133 PDF pages. The references below use the
printed pagination, eight below the PDF page number. The
[companion](https://github.com/muralisubbarao2/Collatzs-conjecture-updates-2-to-PlasmaAIs-results-as-of-Dec-27-2026-based-on-Ram-Calculus/blob/59980d843baf6a6f2d17672b87bf1b14f95bc48c/Ram-Calculus-Collatz-Companion-v52.pdf) and its
[supplement](https://github.com/muralisubbarao2/Collatzs-conjecture-updates-2-to-PlasmaAIs-results-as-of-Dec-27-2026-based-on-Ram-Calculus/tree/59980d843baf6a6f2d17672b87bf1b14f95bc48c)
carry no explicit redistribution license in the copy consulted
on December 27, 2026. Under these terms there is no transcription.
The result pages restate the claims used here.

## Reading status

**Claims checked.** Each entry identifies its assumptions, the
part of the argument checked, and any further deduction. The
[[subbarao_2026_same_side_christoffel_words/_index|shorter report]]
treats the case of a common orientation. Chapter 5 allows the
orientation to vary. The results on two expanding blocks concern
a restricted set of parity words. The mass and first meeting
tests leave convergence from every positive start open.

The numerical exclusions used here have separate integer checks.
In particular, the restrictions on the fourth meeting on
pp. 114–116 matter when quoting the source. The stronger
exclusions appear in the
[[../wiki/theory/g2_divergence/L16211_meetings_on_specified_rises/_index|calculation of competing paths]].
Chapter 24 reports formal checks under different assumptions.
The source files and build records alone do not certify their
correspondence with the printed results. None of the arguments
here depends on those builds.

## Reading notes

On p. 7, a sum of lower bounds for disjoint classes gives a lower
bound on the lower density of their union by finite truncation.
A matching upper bound can require control of the tail. On p. 8
the displayed masses at level two give total variation $5/18$
from the uniform law on units. The smaller value quoted there
applies at level one. The cumulative estimate on p. 118 needs
control of the exceptional rows. To exclude an infinite path,
[[subbarao_2026_collatz_companion/proposition_7_1|a single row bound]]
at arbitrarily large indices suffices.
