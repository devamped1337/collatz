---
name: burda_2026_collatz_error_spectrum/theorem_2
title: "Theorem 2. First visits to an odd target"
desc: |
  At a fixed odd target both lengths are at most of order log H divided by the square root of H.
tags: []
sources: []
created: 2026-12-25T19:39:54Z
updated: 2026-12-25T19:39:54Z
---

# Theorem 2. First visits to an odd target

[[burda_2026_collatz_error_spectrum/_index|Source digest]]

***

Let $y$ be a positive odd target. Run the shortcut from each visitor
$x$ to its first visit to $y$, in $n$ steps with $p$ odd departures.
Close the sets of values of $B=y-3^p2^{-n}x$ and of
$\Delta=-\log_2(1-B/y)$ separately. For $H=\ln(1/\epsilon)$ the
combined length of their closed $\epsilon$-neighborhoods is

$$
O_y((\ln H)/\sqrt H).
$$

Both sets are compact and have zero Hausdorff measure with the
gauges of [[burda_2026_collatz_error_spectrum/theorem_1|Theorem 1]]. For $3\mid y$ both equal
$\{0\}$. Otherwise the two Hausdorff dimensions are equal and
at least $s_0$ (p. 2).

In the transfer in (4.5), at scale $l$ each receiving date has
at most $l+1$ sources. Charge to the original finite sum before
taking any supremum. With $q=2^{-1/32}<49/50$ the cost factor
$2\sum_{l\ge M}(l+1)q^l$ is at most $107400\cdot2^{-32}<1/2$
for $M\ge1024$, by summing the geometric series and its
derivative. The terminal date has no outgoing increment and
needs the separate constant allowance.

Section 6.1 assumes that each fixed nonperiodic odd target $z$
prime to three has $\gg_z(4/3)^q/\sqrt q$ odd starts arriving in
$2q$ steps with $q$ odd departures, for all large $q$. At a given
$q$ their corrections have spacing at least $2(3/4)^q$. Taking
$(3/4)^q$ comparable to the radius and using a fixed inverse
branch for a periodic target gives a lower bound
$\gg_y H^{-1/2}$ for the first length when $3\nmid y$.

[[../wiki/theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]] obtains the count by subtracting
even starts in two adjacent rows. It gives a matching upper bound
and compares local lengths to the first-visit law.
