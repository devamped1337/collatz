---
name: theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/_proof
desc: |
  Every cycle has length ceil(K log2 3), so its margin is eta(K) and the
  margin sum of L13628 groups into the sum of N_K eta(K). Lower bounds on
  eta(K) from L13505 then bound the plain count.
tags: []
sources: []
created: 2026-12-24T10:01:13Z
updated: 2026-12-24T10:01:13Z
---

# theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/_proof

***

For [[theory/g0_cycles/L14641_weighted_count_of_cycles_by_odd_count/_index|L14641]]
the proof uses the margin sums of
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
and the lower bounds on $A\ln2-K\ln3$ of
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|L13505]]. The
[exact checks](evidence/main.py) decide the constants.

## 1. Grouping by odd count

Put $\theta=\log_2 3$. For a cycle $C$ of $T$ other than $\{1,2\}$
with least period $n_C$ and $K_C$ odd elements, L13628 (1a) gives
$\sum_C(n_C-K_C\theta)<0.99254$, with each cycle counted once, and
states that $n_C=\lceil K_C\theta\rceil$ and $K_C\ge12276$. So the
margin of $C$ is $\eta(K_C)$. The terms are positive, since $\theta$ is
irrational and $K\theta$ is never an integer. Grouping the cycles by
their odd count,
$$
 \sum_{K\ge1}N_K\,\eta(K)=\sum_C\eta(K_C)<0.99254 .
$$
This regrouping is L13628 (1a) itself, written by odd count; it is
not a clause of the statement.

## 2. One odd count

Each term of the sum in section 1 is below $0.99254$, so
$N_K\eta(K)<0.99254$, which is clause (a). If $\eta(K)\ge0.49627$, then
$N_K<0.99254/0.49627=2$.

## 3. The count up to X

Let $X\ge1$ and $1\le K\le X$, and put $n=\lceil K\theta\rceil$. Then
$n\ln2>K\ln3$, so L13505 (b) gives
$$
 \eta(K)\ln2=n\ln2-K\ln3>2^{-53}K^{-25/6}\ge2^{-53}X^{-25/6}.
$$
Write $m_X$ for the least $\eta(K)$ over $1\le K\le X$. The number of
cycles with at most $X$ odd elements is
$$
 \sum_{K\le X}N_K\le\frac1{m_X}\sum_{K\le X}N_K\,\eta(K)
 <\frac{0.99254}{m_X}<0.99254\ln2\cdot2^{53}X^{25/6}.
$$
Since $\ln2<0.69315$ and $0.99254\cdot0.69315<0.688$, this is below
$0.688\cdot2^{53}X^{25/6}$.

Corollary 6.2 of the proof of L13505 states that
$|\theta-n/K|>1/(8230K^2)$ for all integers $n$ and $1\le K\le2^{8192}$,
and $|\theta-n/K|>1/(57K^2)$ for $1\le K\le2^{48}$. With
$n=\lceil K\theta\rceil$ this gives $\eta(K)=K(n/K-\theta)>1/(8230K)$.
For $X\le2^{8192}$ every $K\le X$ is in range, so $m_X>1/(8230X)$ and
the count is below $0.99254\cdot8230\,X<8169X$. For $X\le2^{48}$ the
same steps give $m_X>1/(57X)$ and a count below $0.99254\cdot57\,X<57X$.
This is clause (b). $\square$
