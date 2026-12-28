---
name: theory/g0_cycles/L14606_unconditional_depth_balanced_relations/_proof
desc: |
  Clause (c) of L14600 gives a gap above 2^(-9) K^(-14), which exceeds
  (2K)^(-14), the hypothesis of L12662. L328 gives a gap above
  ln 2/(360 K^13.3), which exceeds it too.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:07:46Z
---

# theory/g0_cycles/L14606_unconditional_depth_balanced_relations/_proof

***

This is the proof of
[[theory/g0_cycles/L14606_unconditional_depth_balanced_relations/_index|L14606]].
It uses the statement of
[[theory/g0_cycles/L12662_ordinary_depth_balanced_relations/_index|L12662]]
and clause (c) of
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600]].
Logarithms are natural.

## The hypothesis of L12662

Let the cycle be as in the statement, with $K\ge4096$ rows and total
$A$. Multiplying $2^{e_i}=(3x_i+1)/x_{i+1}$ around the cycle gives
$2^A/3^K=\prod_i(1+1/(3x_i))>1$, so $\Lambda=A\ln2-K\ln3>0$. Clause
(c) of L14600 at $(n,K)=(A,K)$ gives

$$\Lambda>2^{-9}K^{-14}>2^{-14}K^{-14}=(2K)^{-14}.$$

## The conclusion

The cycle satisfies every hypothesis of L12662, the logarithmic one
included, so each of its three relations holds at its threshold. For
$K<4096$ nothing is claimed.

## The route through L328

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
$|\log_23-A/K|>1/(360K^{14.3})$, so

$$\Lambda=K\ln2\Bigl(\frac AK-\log_23\Bigr)>\frac{\ln2}{360K^{13.3}}
>\frac1{540K^{13.3}}>\frac1{2^{14}K^{14}},$$

using $\ln2>2/3$ from the first two terms of
$2\sum_{j\ge0}1/((2j+1)3^{2j+1})$, and $540<2^{14}$,
$K^{13.3}\le K^{14}$. This route rests on Rhin's 1987 Proposition as published.

## Remarks

The hypothesis of L12662 is one-sided, and every positive $3x+1$
cycle has $\Lambda>0$, so the one-sided bound of L14600 suffices.
Native rational sources at other forcings have quotients of spacing
below one and are outside L12662, as its proof notes.
