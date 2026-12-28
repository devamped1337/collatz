---
name: subbarao_2026_collatz_companion/proposition_12_2
title: "Proposition 12.2, displacement along a cycle"
desc: |
  Muralidhara Subbarao counts paths with two zero
  endpoints to bound a weighted displacement and
  the ratio of the least site to the balance height.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Proposition 12.2, displacement along a cycle

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

On pp. 64–65, write the least shortcut period of a
nontrivial positive integer cycle as $gP$ and its odd length
as $N=gK$, with $P,K$ coprime. Write $m$ for the least
odd site and $e_j$ for the shortcut gaps. Set
$$
 \lambda=P/K,\qquad X=(2^\lambda-3)^{-1},\qquad
 \rho=2^\lambda/3,\qquad U=\rho^K.
$$
Rotate to a maximum of $\sum_{i<j}e_i-j\lambda$, start
the sum afresh, and set
$$
 d_j=\lfloor j\lambda\rfloor-\sum_{i<j}e_i,\qquad
 p_j=\rho^j/\sum_{i=0}^{N-1}\rho^i,\qquad H=\sum_{d_j>0}p_j .
$$
Choose $1\le r\le K$ with $3^r\ge X$. For each different
length-$r$ factor of the successive differences of
$\lfloor j\lambda\rfloor$, write the factor as
$a_0,\ldots,a_{r-1}$. Count integer paths from $b_0=0$ to $b_r=0$
with $0\le b_{j+1}\le b_j+a_j-1$. Sum across factors to
get $C_s$ paths with $s$ positive interior levels. For
$t\ge1$ integral,
$$
 H\ge\frac{tK/U-\sum_{s<t}(t-s)C_s}{K(r-1+2t)},\qquad
 \frac mX\le\sum_jp_j2^{-\{j\lambda\}}-\frac H4 .
$$

## Check

The rotation makes $d_j$ nonnegative. Solving the lap
equation for its first site and dividing by $X$ gives
$\sum_j p_j 2^{-\{j\lambda\}-d_j}$. A positive $d_j$
costs at least $1/4$. From a zero level, each later
gap sum of length $i$ is less than $1+i\lambda$, so
the same lap equation bounds the site by $2X$ strictly.

A path fixes the gaps. Two terminal odd sites with equal
preceding gaps differ by a multiple of $2\cdot3^r$.
Thus each listed path occurs at most once. Give a window
$t$ for each positive endpoint and one for each positive
interior site. With the terminal weights the mean is at
most $U(r-1+2t)H$ by shifting backwards at most $K$ steps.
It is at least $t-(U/K)\sum_{s<t}(t-s)C_s$, since the
last $K$ weights give $\max p_j\le U/K$. This proves
the estimate even with many repetitions of the rational
phase.

## Consequence and use

For $K\to\infty$, $P-K\log_2 3\to0$, and $X\le K^{2+o(1)}$
take $r=\lceil\log_3 X\rceil$, $t=\lfloor0.124r\rfloor$.
There are at most $r+1$ factors. A positive run of length
$l$ has increments into the run at most one with positive
sum, hence fewer than $4^l$ lists by counting the deficits
from one. Therefore $C_s\le(r+1)\binom{r-1}{s}4^s$. The
binary entropy in nats at $0.124$ plus $0.124\ln4$ is
below $(\ln3)/2$. The shortfall sum is $o(K)$. Since
$U\to1$, the weighted phase mean tends to $1/(2\ln2)$.
This gives Subbarao's $\limsup m/X<0.69651$.

[[../wiki/theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/_index|L16227]]
uses his endpoint argument with the actual binary phases
of sites. It bounds the mean reciprocal without a return
and gives a smaller constant under these hypotheses.
