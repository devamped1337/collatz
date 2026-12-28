---
name: subbarao_2026_collatz_companion/theorem_5_5
title: "Theorem 5.5, free choice of orientation"
desc: |
  With slopes on one side of the critical slope, each block
  may use its own rounding rule. The possible integer returns
  are powers of six specified words.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Theorem 5.5, free choice of orientation

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 22–23. Use the blocks of
[[subbarao_2026_collatz_companion/theorem_5_3|Theorem 5.3]],
retaining the one-side restriction. Each block may independently
use floors or ceilings and all slopes may be equal. At a block
boundary the words giving integral returns are precisely the
positive powers of one of
$$
                      0,\quad1,\quad01,\quad10,\quad011,\quad110.
$$
In particular, if two slopes occur, the rational return has
reduced denominator at least five. The cut matters. For example,
the rotation $101$ of $011$ need not appear in the list.

## Argument and scope

Theorem 5.5 uses a bound for a linear form in two logarithms
attributed to Rhin, a finite table of rational fixed points,
and [[subbarao_2026_collatz_companion/proposition_5_4|the signed graph]].
Neither the attribution of the logarithm estimate nor the
entire table is needed for the
[[../wiki/theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_proof|elementary proof]]:
it compares three consecutive blocks and, in one remaining case,
the positions of corresponding ones in consecutive blocks.

The [[../wiki/problems/collatz/no_nontrivial_cycles/claims/2026_12_27_subbarao|partial cycle exclusion]]
places no bound on the number of blocks. It leaves products
with slopes on both sides untreated.
