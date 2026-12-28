---
name: evertse_ferretti_2013_quantitative_subspace/proposition_9_2
title: "Proposition 9.2 on absolute successive infima"
desc: "Two bounds on the product of the successive infima for algebraic vectors, including systems with nonzero total weight."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-12-26T08:26:46Z
updated: 2026-12-26T08:26:46Z
---

# Proposition 9.2 on absolute successive infima

***

## Data

Use the [[evertse_ferretti_2013_quantitative_subspace/definitions|normalized absolute values, extension rule, and twisted height]].
Take a number field $K$, $n\ge2$, and an independent tuple
of $n$ linear forms over $K$ at each place. Only finitely many
different forms may occur. The real row weights $c_{iv}$ are
zero outside finitely many places. These are the hypotheses
(2.4)–(2.7). Local sums may be nonzero and there is no bound
on the sum of local maxima. Set
$$
 \alpha=\sum_{v,i} c_{iv},\qquad
 \Delta_{\mathcal L}=\prod_v
    \|\det(L_1^{(v)},\ldots,L_n^{(v)})\|_v .
$$

For $Q\ge1$ and $\lambda\ge0$ let $T(Q,\lambda)$ be the
$\overline{\mathbb Q}$-span of all $x\in\overline{\mathbb Q}^n$
with $H_{\mathcal L,c,Q}(x)\le\lambda$. Define
$$
 \lambda_i(Q)=\inf\{\lambda\ge0\mid\dim T(Q,\lambda)\ge i\}
 \quad(1\le i\le n).
$$
The infimum need not be attained. Taking points over $K$
alone changes the problem.

## Product bounds

Proposition 9.2, (9.1), gives
$$
 n^{-n/2}\Delta_{\mathcal L} Q^{-\alpha}
 \le\prod_{i=1}^n\lambda_i(Q)
 \le 2^{n(n-1)/2}\Delta_{\mathcal L} Q^{-\alpha}.
$$
For $\alpha=0$ this is (9.2), independent of $Q$ on both
sides. A quotient system can retain a nonzero total weight
even when each local sum vanishes in the ambient system.

## Coverage

**Read status: claims checked.** The hypotheses, definitions,
and product bounds were compared with journal images on
pp 518–520 (files 6–8) and 541–542 (files 29–30).
The paper points to Corollary 7.2 of its reference [11].
That proof and the underlying results on absolute successive
infima have not been verified here.
