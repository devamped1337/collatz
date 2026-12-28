---
name: robert_sargos_2003_third_derivative_test/theorem_1
title: "Theorem 1 on a mean of exponential sums with a third derivative bound"
desc: |
  A third derivative between lambda and a constant times lambda
  gives a saving in the first term of the bound for a mean over
  H < h <= 2H, with phase h f / H.
tags: []
sources: []
created: 2026-12-27T02:35:52Z
updated: 2026-12-27T02:35:52Z
---

# Theorem 1 on a mean of exponential sums with a third derivative bound

***

**Source.** [[robert_sargos_2003_third_derivative_test/_index|Robert and Sargos]],
(1.1) on p. 27 and (1.7), Theorem 1, (1.9) on p. 28.

## Statement

Write $e(t)=\exp(2\pi i t)$. Let $M$ be a large integer and
$\lambda$ a small positive real number. The authors suggest
$M\ge10$ and $0<\lambda<1/10$. Let $f$ be real and $C^3$ on
$[1,M]$, with a fixed constant $C$ such that
$$
 \lambda\le f'''(x)\le C\lambda
 \qquad (1\le x\le M).
$$

For any positive integer $H$, choose an integer $M_h$ between
$1$ and $M$ for each integer $H<h\le2H$. For every
$\varepsilon>0$,
$$
 \begin{aligned}
 S&=\frac1H\sum_{H<h\le2H}
       \left|\sum_{m=1}^{M_h} e\left(\frac hH f(m)\right)\right|,\\
 S&\ll_{\varepsilon,C}
 M^\varepsilon\left(
 \frac{M\lambda^{1/6}}{H^{1/9}}+M\lambda^{1/5}+M^{3/4}
 \right)+\lambda^{-1/3}.
 \end{aligned}
$$

## Proof and use

Section 3, pp. 33–35, uses Lemma 4 twice. The first application
gives the intermediate estimate of Lemma 5. In Section 3.2 this
estimate bounds the smaller mean $S_1$ of (2.7) in the second
application.

In the [[../wiki/theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_proof|auxiliary mean for short rank intervals]],
conjugation gives the required positive third derivative.
Taking $f=-HF$ gives phase $-hF$ on a whole band. For an
isolated frequency one, $H=1$ leaves only $h=2$, so one uses
$f=-F/2$.

**Read status.** Claims checked against the print. The proof
is not independently verified here.
