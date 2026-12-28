---
name: astra_2026_relaxed_collatz_conjecture/theorem_1_1
title: "Every start can reach every unit"
desc: |
  The extra choice at even inputs suffices to reach
  any prescribed positive integer prime to three.
tags: []
sources: []
created: 2026-12-26T23:02:40Z
updated: 2026-12-26T23:02:40Z
---

# Every start can reach every unit

[[astra_2026_relaxed_collatz_conjecture/_index|Source digest]]

***

**Read status: proof partially verified.**

## Statement

In Theorem 1.1 on p. 1 use the
[[astra_2026_relaxed_collatz_conjecture/_index|two allowed moves]].
For any positive integers $n,w$ with $3\nmid w$, a finite legal
word carries $n$ to $w$.

## Deduction

Apply upward steps until the current input $x$ is at least
$w$. By [[astra_2026_relaxed_collatz_conjecture/proposition_1_2|Proposition 1.2]]
it suffices to put $2^b/3^a$ in
$$
       \left(\frac{x+1/2+l}{w},\frac{x+1/2+h}{w}\right)
$$
for any open interval $(l,h)$ inside the prescribed row
for $x$. This interval of ratios is above one. The fractional
parts of $-a\log_2 3$, $a\ge2$, are dense by irrationality.
Taking binary logarithms thus gives integers $a\ge2,b\ge0$
as required. The verification of this deduction uses the
fixed-count result at its stated reading status.

The [[../wiki/research/models_computation/relaxed_paths/high_departures|restriction to high departures]]
uses the size of the allowed interval as well as existence
of the path. Mere reachability gives no lower bound on the
sites where the extra moves occur.
