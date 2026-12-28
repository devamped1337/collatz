---
name: subbarao_2026_collatz_companion/section_7_3
title: "Section 7.3, the small surviving starts"
desc: |
  The count of two-block paths through depth 73 and the
  distinction between a minimum and a surviving witness.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Section 7.3, the small surviving starts

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

For positive integer heights take $8h'=9h+s$, $s=0,1$.
Let $M_n$ be the least start at least three admitting $n$
steps, and let $P_n$ count such starts at most $4^n$.
Muralidhara Subbarao (pp. 32–33) reports 27 zero counts in
$P_1,\ldots,P_{73}$, with the maximum five only at 16 and
64. Below $2^{146}$ there are 4,192,895 starts with at least
62 steps. Of these, six reach 71, and none reaches 72.
The endpoint fails after 48 steps.

## Check

Each word gives a unique residue modulo $8^n$. Subbarao
uses four lists of partial sums with a carry allowance for
a truncated weight at each position. In
[[../wiki/theory/models_computation/L16223_two_block_heights_through_depth_86/_index|L16223]]
we round once per list and independently compute the
first 73 populations and 71 minima. The printed statistics
and the individual values given agree. Both computations
test candidates at full precision. The upper endpoint
is checked separately.

## Scope

The companion replays a witness for $M_{85}$ from the
earlier project notes and explicitly leaves its minimality
unchecked. The exclusion below that witness and the count
at depth 86 here use a larger search. The follower coordinate
in those notes is $E(n)=M_n+1$. No asymptotic estimate follows.
