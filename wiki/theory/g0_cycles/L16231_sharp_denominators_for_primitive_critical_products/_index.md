---
name: theory/g0_cycles/L16231_sharp_denominators_for_primitive_critical_products
desc: |
  Matching order for denominators at the critical
  weight. The lower bound holds also for arbitrary
  pairs of balanced words of distinct slopes and for
  arbitrary words with a repeated longest block, under
  a bound on the sum of absolute slope errors.
tags: []
sources: []
id: L16231
statement: |
  For a primitive binary word w of length n, weight k,
  put Q=log_2(|D|/gcd(N,D)), D=2^n-3^k, and
  N=sum_(i:w_i=1) 2^i 3^(ones after i), starting at i=0.
  Let w be a product of J,K positive numbers of copies
  of two words a,b of distinct slopes, of lengths l_i
  and weights k_i. Suppose both are balanced (counts on
  equal length factors differ by at most one), or some
  block of greatest length occurs at least twice. Put
  R=max(1,J|l_a log_3 2-k_a|+K|l_b log_3 2-k_b|).
  If R<=n^(1/3), then uniformly Q >> sqrt(n/R) F(n),
  F(n)=(ln n)^3/(ln ln n)^2. At the critical weight
  k=floor(n log_3 2) for same-side neighboring lower
  Christoffel words or their reversals R=1 and the
  order sqrt(n) F(n) is attained along unbounded lengths.
  [map: shortcut T on rational sites of odd denominator]
status: proved
tier: 0
depends_on:
- L14456
- L15739
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16231_sharp_denominators_for_primitive_critical_products

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16231_sharp_denominators_for_primitive_critical_products/_proof|_proof]]: Bound the loss at a block exchange, separate
the shifted cuts, and compare the two gap spectra.

***

**The logarithm of the least possible reduced denominator
has a sharp order along unbounded lengths.** The lower
bound uses the Fourier supports of two lists of gaps.
They have the same relative size.

## Statement

Use a binary word $w$ of length $n$ and weight $k$.
Assume it is primitive, meaning that it is no proper
power as a word of bits. Put
$$
 D=2^n-3^k,\qquad
 N=\sum_{i:w_i=1}2^i3^{\sum_{j>i}w_j},\qquad
 Q=\log_2\frac{|D|}{\gcd(N,D)}
$$
with positions numbered from zero. This is the binary
logarithm of the reduced denominator of the rational
return $N/D$.

Let $w$ be made up of $J>0$ copies of a word $a$ and
$K>0$ copies of a word $b$, in any order. The two words
may vary with $n$, but a given type always denotes the
same word. Write $l_i,k_i$ for their lengths and weights.
Require $k_a/l_a\ne k_b/l_b$. Assume either

* each of the two words is balanced, meaning that its
  factors of equal length differ in weight by at most
  one, or
* a block of maximal length occurs at least twice in
  this decomposition.

For $\lambda=\log_3 2$ define
$$
 R=\max(1,J|l_a\lambda-k_a|+K|l_b\lambda-k_b|),\qquad
 F(n)=\frac{(\ln n)^3}{(\ln\ln n)^2}.
$$
Then, uniformly as $n\to\infty$,
$$
             R\le n^{1/3}\quad\Longrightarrow\quad
             Q\gg \sqrt{n/R}\,F(n).
$$

This allows either sign of $D$. When both slopes are
below $\lambda$ and $k=\lfloor n\lambda\rfloor$, we have
$R=1$. For the neighboring Christoffel pairs of
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456(1)]]
the order $\sqrt n F(n)$ is attained along unbounded
lengths in each common orientation. Indeed lower and
upper Christoffel words are balanced by subtracting
their prefix counts, and the examples there give the
matching upper bound.

## What was on file and what is new

In [pull request 59](https://github.com/plasma-ai/collatz/pull/59),
rbajaj5 uses [[research/g0_cycles/critical_product_denominators|signed combinations of cuts]]
and a frequency count for cyclic colorings to obtain
$Q\gg\sqrt{n F(n)}$ for the primitive products in L14456(1).
The [[research/g0_cycles/critical_product_spectrum|whole-period comparison]]
adds shifts to the signed sums. Here the equality of
the two relative support sizes lets us use the simpler
coloring argument on the less frequent block. Bounding
the exchange determinant by means of a repeated factor
also permits nonneighboring slopes, blocks of either
orientation, and a growing $R$. Compare the spacing
argument in [[theory/g0_cycles/L16209_christoffel_words_in_both_orientations/_proof|L16209]].

## What it does not give

For slopes straddling $\lambda$, a small $|n\lambda-k|$
alone is insufficient. Split a primitive word of weight
$\lfloor n\lambda\rfloor$ into its individual bits. Both
single letters are balanced and have different slopes.
The required sum of absolute errors then grows linearly.
The proof below gives examples in which a lower bound
of order $\sqrt n F(n)$ actually fails with bounded net
error alone. No general integer cycle exclusion follows.

## Standing

Proved, tier 0. Only the examples use L14456. For the
lower bound we need a fixed power separating the two
logarithms. The appendix to
[[theory/g0_cycles/L15739_denominators_at_small_total_excess/_proof|L15739]]
gives one. We use the prime number theorem only in the
form $p_j\asymp j\ln j$ for the $j$th prime. The proof
requires neither the full asymptotic for small supports
nor a numerical threshold. Independent mathematical readers
(GPT-6) checked the two support counts, the identity relating
them, the growth conditions, and the counterexample for net
error.

## How to verify

Check the loss from the common divisor of the exchange
determinant and $G$. In the signed sums, distinguish
grouping the terms by a pair of exponents from evaluating
the resulting integer. In the path identity, compare
the supported frequencies after projecting both periods
to their common divisor.

## Roadmap

For bounded $R$, dropping both local restrictions on
the blocks would cover every primitive word of critical
weight. Indeed, cutting off its last bit leaves two
distinct slopes and $R\le3$. The first block then need
not repeat or contain two long equal factors.
