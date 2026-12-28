---
name: evertse_ferretti_2013_quantitative_subspace/proposition_12_1
title: "Proposition 12.1 on nonvanishing on hyperplanes"
desc: "An order bound for a nonzero normalized derivative at a grid point on a product of hyperplanes of large Euclidean height."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-12-26T08:26:46Z
updated: 2026-12-26T08:26:46Z
---

# Proposition 12.1 on nonvanishing on hyperplanes

***

## Degrees and heights

Take integers $m,N\ge2$, real $0<\varepsilon\le1$ and a
nonzero polynomial $P$ over $\overline{\mathbb Q}$ in $m$
blocks of $N$ variables. In block $h$ require homogeneity
of positive integer degree $r_h$, with
$$
 r_h/r_{h+1}\ge2m^2/\varepsilon\qquad (h<m).
$$
Use the [[evertse_ferretti_2013_quantitative_subspace/definitions|Euclidean height $H_2$]]
on the coefficient list of $P$ and on the exterior coordinates
of linear hyperplanes $T_h$ in $\overline{\mathbb Q}^N$.
For each $h$ require
$$
 r_h\ln H_2(T_h)\ge
 (N-1)(3m^2/\varepsilon)^m
 \left(\sum_{a=1}^m r_a+\ln H_2(P)\right).
$$
These are (12.3) and (12.4), with the second in logarithms.

## Grid conclusion

Choose any basis of each $T_h$. Its grid consists of the
integer combinations with every coefficient of absolute value
at most $N/\varepsilon$. The definition above Proposition 12.1
uses integral grid sizes while the proposition allows real
$\varepsilon$. The application here uses reciprocal integers,
so that $N/\varepsilon$ is integral.

There are nonzero grid vectors $x_h\in T_h$ and nonnegative
integer orders $i_{hl}$, $1\le h\le m$, $1\le l\le N$, with
$$
 \sum_{h=1}^m r_h^{-1}\sum_{l=1}^N i_{hl}\le2m\varepsilon
$$
such that the coefficient of $\prod_{h,l}Z_{hl}^{i_{hl}}$
in $P(x_1+Z_1,\ldots,x_m+Z_m)$ is nonzero. This coefficient
is the partial derivative divided by $\prod_{h,l}i_{hl}!$,
as in (12.2), (12.5) and (12.6).

## Coverage

**Read status: claims checked.** The height conventions,
block notation, normalized derivatives, grids, and statement
were checked on journal images on pp 534–536 (files 22–24)
and 551–552 (files 39–40). The paper cites Lemma 26 of its
reference [9]. Its proof and the underlying nonvanishing
theorems have not been verified here.
