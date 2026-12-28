---
name: subbarao_2026_collatz_companion/proposition_5_4
title: "Proposition 5.4, cycles inside a signed interval"
desc: |
  The graph of shortcut steps with both ends between −9,464
  and 9,464 has five cycles. The least absolute value on any
  other putative cycle would drop or exit within 59 steps.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Proposition 5.4, cycles inside a signed interval

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 20–21. Take the integer shortcut
$T(2u)=u$, $T(2u+1)=3u+2$. Keep exactly the edges with
both endpoints in $[-9464,9464]$. The cycles in this graph
have the following representatives, least periods, and numbers
of starts that reach them before exit.

| Representative | Period | Starts |
| ---: | ---: | ---: |
| $0$ | 1 | 1 |
| $-1$ | 1 | 1,953 |
| $1$ | 2 | 5,816 |
| $-5$ | 3 | 1,750 |
| $-17$ | 11 | 1,783 |

A closed walk of a specified positive length begins exactly at
a cycle site whose period divides that length. A path that
leaves the interval is outside this assertion.

## Argument

For each vertex outside the first column, a finite check finds
a smaller absolute value or an exit within 59 steps. Neither
can occur at a least magnitude on an internal cycle. The bound
is attained at $27$. Iterating to the first exit or repeat gives
the last column. The [[subbarao_2026_collatz_companion/theorem_5_5|classification of block products]]
uses only the list of cycles. The
[[../wiki/theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_proof|independent argument]]
explains why the interval suffices.
