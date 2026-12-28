---
name: subbarao_2026_collatz_companion/proposition_2_1
title: "Proposition 2.1, the time needed to decrease a corrected logarithm"
desc: |
  Subbarao’s odd run obstructs uniformly short return rules.
  It also gives the initial rise in a count of long delays.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Proposition 2.1, the time needed to decrease a corrected logarithm

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Let $T$ halve even positive integers and send odd $x$ to
$(3x+1)/2$. For $V(x)=\ln(x+1)+o(\ln x)$ suppose every
sufficiently large $x$ admits a prescribed positive integer
$\tau(x)$ with $V(T^{\tau(x)}x)<V(x)$. Muralidhara Subbarao
(pp. 4–5, crediting his TR19) proves
$$
              \limsup_{x\to\infty}\tau(x)/\log_2(x+1)\ge1.
$$

## Check

The first $k$ steps from $x=2^k-1$ give $x_i+1=2^{k-i}3^i$.
Taking the prescribed returns successively, each selected
site through time $k$ has $V(x_i)\le V(x)$. Since the
correction is $o(k)$ uniformly on the run, such $i$ are
$o(k)$. The return that first crosses time $k$ takes at
least $k-o(k)$ steps from a site with binary logarithm
$k+o(k)$.

## Further deductions

Counting also the time needed to lose the gain gives the
elementary constant $\log_2 3$. Combining this run with
successive parity counts gives a larger lower bound and a
counting theorem for arbitrary corrections. See
[[../wiki/theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/_index|L16225]].
The shifts of the logarithm need not be continuous or
monotone.
