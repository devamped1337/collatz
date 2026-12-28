---
name: subbarao_2026_collatz_companion/section_15_2
title: "Section 15.2, bounded sampling of the inverse law"
desc: |
  A bounded subsequence from above is equivalent to a finite
  sum of discounted masses over the successive returns to
  Subbarao's selected sites.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Section 15.2, bounded sampling of the inverse law

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 82–83, with the notation of
[[subbarao_2026_collatz_companion/proposition_15_2|Proposition 15.2]].
Write
$$
 Q_m=\sum_{y\le3^m,\ y\ {\rm odd}}(u_m(y)-1/y),\qquad
 a_j=\|\mathcal R_1^j e_1\|_1.
$$
There is an unbounded sequence of indices on which $Q_m$
is bounded above exactly when $\sum_{j\ge0}a_j<\infty$.

## Argument and scope

The signed sources for $Q_m$ start at different dates.
Moving them to date zero costs a bounded error by their first
time moment. The remaining centered periodic row has bounded
partial harmonic sums. The correction to the first selected
site telescopes, so
$$
                   Q_m=\sum_{j<m}\|A_1^j e_1\|_1+O(1).
$$
The potential $V$ has bounded upward increments and drops
uniformly on every unselected step. This compares the sum
over odd times with the sum over returns. A separate pair
of dyadic tests on p. 83 requires both conditions together.

For the [[../wiki/theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/_index|criterion using actual times to cycle entry]],
the odd-time increments have an absolutely summable error.
Finiteness does not force a single cycle.
