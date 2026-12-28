---
name: subbarao_2026_collatz_companion/lemma_12_3
title: "Lemma 12.3, comparison at a fixed shift"
desc: |
  Integer sign changes single out the pairs x and 8x+1
  on cycles of small odd spread.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Lemma 12.3, comparison at a fixed shift

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

In a least positive integer lap let $N$ be the number of
odd sites, $n$ the number of shortcut steps, and $m,M$
the least and greatest odd sites. For successive odd
sites $x_i$, put $\lambda=n/N$. Muralidhara Subbarao
(p. 65) proves that if $M\le9m+1$ and $0<h<N$, then
$h\lambda$ is nonintegral and
$$
        \lfloor h\lambda\rfloor<
        \sum_{j=0}^{h-1}\log_2(3+1/x_{i+j})<
        \lceil h\lambda\rceil
$$
at every $i$. For $M<16m$ there are at least
$\gcd(N,n)-1$ distinct odd sites $x$ with $8x+1$ on the lap.

## Check

Let $e_i=\nu_2(3x_i+1)$ and compare the sum to an integer
$b$. Its difference from $b$ has the sign of
$x_{i+h}-2^{b_i}x_i$, where $b_i=b-\sum_{j<h}e_{i+j}$
with $j$ starting at zero. Equality is impossible for
distinct odd sites. At a positive-to-negative crossing
the step equations give
$0<3(x_{i+h}-2^{b_i}x_i)<2^{b_i}-1$. Thus $b_i\ge3$
and below $16m$ only $x_{i+h}=8x_i+1$ remains. Its next
two odd sites are $6x_i+1,9x_i+2$. This rules out a
crossing under the first hypothesis. The mean of the sums
is $h\lambda$. Each of the $\gcd(N,n)-1$ shifts with
integral mean forces a different lower site.

See also
[[../wiki/theory/g0_cycles/L15927_spacing_at_cycle_crossings/_index|L15927]]
and [[subbarao_2026_collatz_companion/theorem_12_4|Theorem 12.4]].
