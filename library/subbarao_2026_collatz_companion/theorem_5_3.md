---
name: subbarao_2026_collatz_companion/theorem_5_3
title: "Theorem 5.3, heights with a common orientation"
desc: |
  The largest absolute value on a mixed rational cycle is at most
  six times the denominator times the square of the longest block
  length, plus that length.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Theorem 5.3, heights with a common orientation

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 18–20. For $0\le k\le l$ coprime, form a block
whose initial counts of ones are $\lfloor ik/l\rfloor$ at
lengths $0\le i\le l$. Alternatively use ceilings throughout.
Concatenate blocks of at least two different slopes $k/l$, all
on one side of $\log_3 2$, using the same rounding rule throughout.

The 0 and 1 branches $x/2$ and $(3x+1)/2$ determine a rational
return. Let $q$ be its reduced denominator, $L$ the largest block
length, and $r=\lfloor(L-1)/2\rfloor$. Every site has magnitude
at most $6qL^2+L$. If $L\ge3$, then
$$
                  2^r\le6q^2L^2+qL,\qquad
                  q\ge \frac{2^{r/2}}{\sqrt7\,L}.
$$

## Argument

A whole block contracts in one time direction. At most one
slope can give very weak contraction. At consecutive copies the
entry magnitudes would be either too close for the rational grid
or equal, which would force that slope to be the mean. Two
blocks therefore suffice to bound the largest entry. Equal factors
within a longest block then give the denominator estimate.

The [[subbarao_2026_same_side_christoffel_words/theorem_6_1|estimate in Report I]]
uses a larger allowance for the constant term. Subbarao distinguishes
the two constants in (5.2). The [[../wiki/theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_index|height estimate with both orientations]]
uses three blocks when the orientation can change.
