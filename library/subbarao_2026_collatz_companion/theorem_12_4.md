---
name: subbarao_2026_collatz_companion/theorem_12_4
title: "Theorem 12.4, simultaneous preceding histories"
desc: |
  A common count of two inverse histories constrains the
  number of aligned shifts at odd spread below ten.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Theorem 12.4, simultaneous preceding histories

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

In the notation of [[subbarao_2026_collatz_companion/lemma_12_3|Lemma 12.3]]
put $g=\gcd(N,n)$ and $\Delta=M-9m-2$. For $m\ge100000$,
$M<10m$, and $g\ge3$, Muralidhara Subbarao (v38, p. 66)
proves
$$
          g-1\le\max\{(\Delta/12)^{1/2},
                         3^{-62}(\Delta/12)^{149/200}\}.
$$
Thus $\Delta\ge12(g-1)^2$ for $g-1\le3^{126}$.

## Check

For each forced pair $x,8x+1$ the lower site is three
modulo four in $[m,m+\Delta/9]$. The least $r$ with
$3^r>\Delta/36$ makes the preceding $r$ gaps determine
$x$ uniquely, since they already fix $x$ modulo $3^r$.
Thus $3^r\le\Delta/12$ when there are two pairs.
Count both histories jointly for their first 256 gaps.
The exact checks give $F_i^2\le3^i$ through that depth
and $(69F_{256}3^{62})^{200}<3^{149\cdot256}$.
Continue the first history in blocks of 512. The 23
initial intervals for $x/m$ are chosen once, and the
factor three is needed only at the final incomplete
block. This gives the estimate.

The argument counts all pairs. The calculation and
sharper spacing in [[../wiki/theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/_index|L16226]]
use this observation. They distinguish the first failure
of a counting bound from an actual cycle.
