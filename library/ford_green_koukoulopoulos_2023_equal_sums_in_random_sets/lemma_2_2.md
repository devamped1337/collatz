---
name: ford_green_koukoulopoulos_2023_equal_sums_in_random_sets/lemma_2_2
title: "Lemma 2.2 on the logarithmic intervals occupied by prime factors"
desc: |
  For a uniform integer up to X and the intervals of (2.1)–(2.3),
  the occupied index set has total variation distance O(1/log log X)
  from independent selections with probabilities 1/i.
tags: []
sources: []
created: 2026-12-26T19:27:28Z
updated: 2026-12-26T19:27:28Z
---

# Lemma 2.2 on the logarithmic intervals occupied by prime factors

***

**Source.** Section 2.2 of the [[ford_green_koukoulopoulos_2023_equal_sums_in_random_sets/_index|preprint of Ford, Green, and Koukoulopoulos]],
equations (2.1)–(2.3) on p. 7 and Lemma 2.2 on p. 8.

## Statement

Use natural logarithms. Let $X$ be large and take
$1\le K\le(\log X)^{1/2}$. Set
$$
 I=\left\{i\in\mathbb N:
 \left\lfloor K(\log\log X)^3\right\rfloor
 \le i\le\left\lfloor\frac{K\log X}{2\log\log\log X}\right\rfloor
 \right\}.
$$
Draw $m$ uniformly among the positive integers at most $X$.
Put $i\in I$ in $J(m)$ when some prime factor of $m$ lies in
$(\exp(i/K),\exp((i+1)/K)]$. Independently include each
$i\in I$ in a model set $A$ with probability $1/i$.

For every family $\mathcal F$ of subsets of $I$,
$$
 \left|\Pr(J(m)\in\mathcal F)-\Pr(A\in\mathcal F)\right|
       \ll 1/\log\log X
$$
uniformly over the families. In particular the event can use
many different indices and can change with $X$. It records
presence, without counting prime multiplicities.

## Proof and use

On p. 8 the authors first compare occupancy with that of
independent Poisson variables whose parameters are sums of
prime reciprocals in the intervals, using their reference
[11, Theorem 1]. They then sum the errors of comparison
with Bernoulli indicators, using (2.4) and (2.5).

The [[../wiki/theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_proof|signed-sum construction]]
uses one event on the entire index set. After transfer it
chooses one prime divisor per used interval, so no assumption
on the conditional distribution within an interval is needed.

**Read status.** The hypotheses and conclusion were checked
against the images of pp. 7–8. The proof and its cited
estimates have not been independently verified.
