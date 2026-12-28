---
name: subbarao_2026_collatz_companion/proposition_16_1
title: "Proposition 16.1, finite entrance weights"
desc: |
  On finite domains closed under moves from unselected sites,
  the entire incoming mass can be evaluated by subtraction.
  Its distribution at the first selected site converges in norm.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Proposition 16.1, finite entrance weights

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 84–86, with
[[subbarao_2026_collatz_companion/proposition_15_2|the notation of Chapter 15]].
For a finite set $D$ of positive odd sites put
$$
        f_D(y)=w(y)-\sum_{x\in D:Sx=y}c(x)
              =\sum_{x\notin D:Sx=y}c(x)\quad(y\in D),
$$
zero elsewhere. This is nonnegative. Suppose $D$ contains
all odd sites through $Y\ge1$ and contains $Sx$ whenever
$x\in D$ is unselected. For every $B>0$ and fixed $s_0$,
$$
 \sup_{0\le s\le s_0}\|H_s f_D-e_s\|_1
                     \ll_{B,s_0}(1+\log Y)^{-B}.
$$

## Argument and scope

Take one step from the unselected sites in the finite set.
All terms missing in the limit are tails of functions with
every logarithmic moment, apart from outflow through $x\in D$
with $Sx\notin D$. Such $x$ are selected and larger than $Y/2$,
so the same estimate applies. A full interval need not have
this property. Its raw mass has a different limit.

The [[../wiki/theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_proof|tilted-minimum calculation]]
uses this boundary identity and identifies each limiting weight
by a natural mean.
