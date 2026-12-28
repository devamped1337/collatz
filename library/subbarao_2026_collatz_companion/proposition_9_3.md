---
name: subbarao_2026_collatz_companion/proposition_9_3
title: "Proposition 9.3, a finite crossing test"
desc: |
  A path from below an interval must leave several distinct
  starts in it. Subbarao converts a shortage there into
  a lower bound on the least possible start.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Proposition 9.3, a finite crossing test

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Result

Use Muralidhara Subbarao's heights, steps, and minima from
[[subbarao_2026_collatz_companion/proposition_7_1|Proposition 7.1]].
Proposition 9.3 on p. 49 takes integers $3\le a<b$ and
$n,k,t\ge0$ such that $3\rho^t\ge a$ and $\rho^{k+1}a\le b$.
Then
$$
 \#([a,b)\cap\mathcal L_n)\le k
                       \quad\Longrightarrow\quad M_{n+k+t}\ge a .
$$

## Check

A path from below $a$ reaches the interval by time $t$ since
$h'\ge\rho h$. The predecessor is at most $a-1$, so the
entry height plus one is at most $\rho a$. The entry and
next $k$ heights are strictly below $b$. Each of them
admits $n$ further steps. This contradicts the count.

Both this argument and that of Proposition 7.1 use only the
two growth inequalities and strict increase. For the paths
in [[../wiki/theory/models_computation/L16218_longest_chains_of_two_blocks/_index|L16218]]
one can replace three by one and $\rho$ by the rational base.
None of the crossing tests supplies the required shortage
at arbitrarily late indices.
