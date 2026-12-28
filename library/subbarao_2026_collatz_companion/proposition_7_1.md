---
name: subbarao_2026_collatz_companion/proposition_7_1
title: "Proposition 7.1, many starts from one path"
desc: |
  Subbarao bounds the least start at a later depth by
  counting all admissible starts in a finite interval.
  The resulting criterion is for the two expanding blocks.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Proposition 7.1, many starts from one path

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Result

On p. 31 of *Ram Calculus and the Collatz Problem*, Muralidhara
Subbarao uses the height $h=(x+5)/2$ at the start of a block
$110$ or $101$ of shortcut parities. Put $\rho=9/8$. An
allowed step is $8h'=9h+b$, with $b=0$ or $1$. Write
$\mathcal L_n$ for the heights admitting $n$ steps,
$M_n=\min(\mathcal L_n\cap[3,\infty))$ and
$A_n(X)=\#(\mathcal L_n\cap[3,X])$. For integers $n,k,X\ge0$,
$$
             A_n(X)\le k
   \quad\Longrightarrow\quad
             M_{n+k}+1\ge(X+2)\rho^{-k}.
$$
Thus no positive path lasts forever exactly when
$\log_\rho(X+2)-A_n(X)$ is unbounded above.

## Check

From $M_{n+k}$ the first $k+1$ sites are distinct. Each
admits $n$ more steps. At least one exceeds $X$, and at
each step $h'+1\le\rho(h+1)$. This proves the inequality.
If there is no infinite path, each fixed finite interval
eventually empties, giving the reverse implication. At $n=0$
the minimum is three. At $n\ge1$ neither one nor two is legal.

In §11.1 (p. 56) the row at $m$ counts $3\le h<64^m$
with $3m-2$ steps. Its size $p_m$ contributes to a cumulative
test. The warning about exceptional rows in §23.3 (p. 118)
concerns an upper bound on that sum. By the single-row
inequality, $p_m\le6m$ at arbitrarily large individual
indices would already exclude infinite paths.

[[../wiki/theory/models_computation/L16218_longest_chains_of_two_blocks/_index|L16218]]
uses a maximum in place of a sum and gives the exact eventual
values in the presence of an infinite path.
