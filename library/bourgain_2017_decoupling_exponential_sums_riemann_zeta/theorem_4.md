---
name: bourgain_2017_decoupling_exponential_sums_riemann_zeta/theorem_4
title: "Theorem 4 on exponential sums with a smooth phase"
desc: |
  On the complete interval from M/2 to M, normalized derivatives
  of orders two, three and four bounded away from zero give a
  bound of M^(1/2) T^(13/84 + epsilon) for T^(17/42) <= M <= T^(1/2).
tags: []
sources: []
created: 2026-12-27T02:35:52Z
updated: 2026-12-27T02:35:52Z
---

# Theorem 4 on exponential sums with a smooth phase

***

**Source.** Section 3 of [[bourgain_2017_decoupling_exponential_sums_riemann_zeta/_index|Bourgain's preprint]],
(3.1)–(3.2) on p. 14 and Theorem 4, (3.19) on p. 19.
Section 5, item (b) on p. 20, spells out the interval
denoted by $m\sim M$.

## Statement

Write $e(t)=\exp(2\pi i t)$. Let $F$ be smooth and real on
$[1/2,1]$. For some fixed $0<c\le 1$ require
$$
 \min_{2\le j\le 4}|F^{(j)}(x)|>c
 \qquad(1/2\le x\le 1).
$$
For sufficiently large $T$ and $M\ge 1$ put
$f(u)=TF(u/M)$ on $[M/2,M]$. For each $\varepsilon>0$,
$$
 \left|\sum_{m\in [M/2,M]\cap\mathbb Z} e(f(m))\right|
 \ll M^{1/2}T^{13/84+\varepsilon}
 \qquad\left(T^{17/42}\le M\le \sqrt T\right).
$$
Both endpoints in the condition on $\log M/\log T$ are included.

## Proof and use

Bourgain combines the mean value estimate of Corollary 3
on p. 14 with bounds for the second spacing problem. For
$M\ge T^{3/7}$ use (3.13) on p. 17. Below that threshold the
last two cases of (3.18) on p. 18 suffice. Up to the epsilon
loss, compare the sixth power with $M^3T^{13/14}$. The term
$M^4T^{1/2}$ fits for $M\le T^{3/7}$, and $M^2T^{4/3}$ fits
for $M\ge T^{17/42}$.

The [[../wiki/theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_proof|rank profile argument]]
uses the estimate uniformly for smooth families with a
common $c$ and uniform upper bounds on each fixed derivative.
The theorem does not specify the implied constant's dependence
on $F$. The application handles shorter intervals by completion.
Adding a linear term to the phase preserves all three derivative
conditions.

**Read status.** Claims checked against the page images.
The proof and its cited estimates have not been independently
verified.
