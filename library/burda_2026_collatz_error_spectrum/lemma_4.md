---
name: burda_2026_collatz_error_spectrum/lemma_4
title: "Lemma 4. Covering by the remaining odd count"
desc: |
  Shortest witnesses survive only where adjacent starts have yet to synchronize.
tags: []
sources: []
created: 2026-12-25T19:39:54Z
updated: 2026-12-25T19:39:54Z
---

# Lemma 4. Covering by the remaining odd count

[[burda_2026_collatz_error_spectrum/_index|Source digest]]

***

Fix a positive odd target $y$. For each $p\ge1$, take all the
visits $T^a z=y$ of the shortcut with odd $z\le Q$ and $p$ odd
departures, including repeat visits. Put $A=3^p2^{-a}$ and
$B=y-Az$. Let $U_p$ be the union of $[B,B+LA]$ for these visits.
For $Q\ge2$ and $L\ge1$, the sum of the lengths of $U_p$ is
$O_y(L\sqrt{1+\ln Q})$.

Burda credits the cover and logarithmic telescope to lyapunov_weaver,
*Natural Collatz terminal laws, clock phase, and orbit minima*,
§§2 and 4 (see §1.2 and the heading of Lemma 4).

At a covered point choose a witness of least duration. If $z+1$
synchronizes with $z$ early enough, with equal odd count, deleting
its initial halvings gives a shorter witness. Appendix A bounds
the fraction of adjacent pairs still unsynchronized after $k$
steps by $O(k^{-1/2})$.

For the containment check, write $j=v_2(z+1)\ge1$. The shorter
path has multiplier $2^jA$ and correction $B-A$. Its interval
contains the original because $2^jL-1\ge L$. For fixed $p$ a
given start contributes at most once, since a return to an odd
target uses an odd input. In summing over $p$ at a periodic
target the successive multipliers from that start decrease by
the fixed lap ratio, strictly less than one. This explains
why permitting all visits costs at most a target-dependent factor.

For the use of (3.2), follow the suffix corrections $B_i$ and
multipliers $A_i$ of one path. At $B_0<r\le y$ the numbers
$(r-B_i)/A_i$ follow the same affine branches as the integers.
[[../wiki/theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]] uses both facts with the
first-visit restriction and a local interval test.
