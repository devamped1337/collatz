---
name: theory/g0_cycles/L14600_one_sided_linear_form_floor/_proof
desc: |
  Split at the slope 8/5. Above it the gap is linear in K. Below it,
  reduce n/K and use Khinchin's two theorems with the digit clause of
  L2920 up to the cap, and the sector bound of L2921 in the coordinates
  2K-n, 2n-3K beyond it. Compare the three bounds with the two targets.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:07:46Z
---

# theory/g0_cycles/L14600_one_sided_linear_form_floor/_proof

***

This is the proof of
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600]].
It uses the digit clause of
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920]],
the sector bound of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]],
and Theorems 13 and 19 of Khinchin's book. Logarithms are natural.
Put $\alpha=\log_23=\ln3/\ln2$. It is irrational, since no positive
power of $2$ equals a positive power of $3$. Throughout, $n,K\ge1$
and $\Lambda=n\ln2-K\ln3>0$, so $n/K>\alpha$.

## Facts used

* $3/2<\alpha<8/5$, from $2^3<3^2$ and $3^5<2^8$, and
  $\alpha>79/50$, from $2^{79}<3^{50}$.
* $\ln2>2/3$, from the first two terms of
  $\ln2=2\sum_{j\ge0}1/((2j+1)3^{2j+1})$.
* $e^x<1+x+x^2$ for $0<x<1$, since the series of $e^x-1-x$ is
  $x^2(1/2+x/6+\cdots)<x^2(e-2)$.

## Clause (a)

If $5n\ge8K$, then
$$
 \Lambda\ge\tfrac85K\ln2-K\ln3=\tfrac K5\ln\tfrac{256}{243}.
$$
Here $256/243>421/400=1+\tfrac1{20}+\tfrac1{400}>e^{1/20}$; the
first inequality is $102400>102303$. Hence
$\ln(256/243)>1/20$ and $\Lambda>K/100$.

## Clause (b)

Let $5n<8K$ and $K\le\mathrm{cap}$. Put $g=\gcd(n,K)$, $p=n/g$ and
$q=K/g$, so $p/q$ is reduced, $q\le K$ and
$$
 \Lambda=K\ln2\,(p/q-\alpha)>0 .
$$

*If $p/q$ is not a convergent of $\alpha$.* By Khinchin's Theorem 19
a reduced fraction within $1/(2q^2)$ of $\alpha$ is a convergent, so
$p/q-\alpha\ge1/(2q^2)$.

*If $p/q$ is a convergent $p_k/q_k$.* Then $q_k=q\le\mathrm{cap}$.
The digit clause of L2920 says that the partial quotient $a_{k+1}$
that follows a convergent of denominator at most the cap is below
$2^{32}$, so $a_{k+1}\le2^{32}-1$. With $q_{k-1}\le q_k$ (and
$q_{-1}=0$),
$$
 q_{k+1}+q_k=a_{k+1}q_k+q_{k-1}+q_k\le(2^{32}+1)q_k .
$$
Khinchin's Theorem 13 gives
$|\alpha-p_k/q_k|>1/(q_k(q_{k+1}+q_k))\ge1/((2^{32}+1)q^2)$.

In both cases $p/q-\alpha>1/((2^{32}+2)q^2)$, hence
$$
 \Lambda>\frac{K\ln2}{(2^{32}+2)q^2}=\frac{g^2\ln2}{(2^{32}+2)K}
 \ge\frac{\ln2}{(2^{32}+2)K}.
$$
Finally $\ln2/(2^{32}+2)>2^{-33}$: by $\ln2>2/3$ it suffices that
$2^{34}>3(2^{32}+2)$, which holds since $2^{34}=4\cdot2^{32}$.

## The sector bound in the coordinates $n,K$

This step, which the proof of clause (c) uses beyond the cap, is the
first assertion of L2921 written in the coordinates $n,K$.
Let $5n<8K$ and put $N=2K-n$, $c=2n-3K$, both integers. From
$n/K<8/5<2$ follows $N\ge1$. From $n/K>\alpha>3/2$ follows $c>0$. The
inequality $c<N/2$ reads $4n-6K<2K-n$, that is $5n<8K$. Expanding,
$$
 c\ln\tfrac43-N\ln\tfrac98
 =(2n-3K)(2\ln2-\ln3)-(2K-n)(2\ln3-3\ln2)
 =n\ln2-K\ln3=\Lambda>0 .
$$
So $(N,c)$ satisfies the hypotheses of the first assertion of L2921,
which gives $\Lambda>2^{-18433}N^{-14/3}$. Since
$N=2K-n<(2-\alpha)K<K$, this is greater than
$2^{-18433}K^{-14/3}$.

## Clause (c)

Let $K\ge4$. Then $n>\alpha K>6$, so $n\ge7$. Three cases.

*Case $5n\ge8K$.* By (a), $\Lambda>K/100\ge1/25$. Both targets are
smaller: $2^{-9}K^{-14}<1/25$, and $n^{-133/10}<n^{-2}\le1/49$.

*Case $5n<8K$ and $K\le\mathrm{cap}$.* By (b), $\Lambda>2^{-33}/K$.
First, $2^{-33}K^{-1}>2^{-9}K^{-14}$ is $K^{13}>2^{24}$, true since
$K^{13}\ge4^{13}=2^{26}$. Second, $n>\tfrac{79}{50}K$ gives
$n^{-133/10}<(\tfrac{79}{50}K)^{-133/10}$, and
$2^{-33}K^{-1}\ge(\tfrac{79}{50}K)^{-133/10}$ is, after raising to the
tenth power,
$$
 K^{123}\,(79/50)^{133}\ge2^{330}.
$$
At $K=4$ this is $79^{133}\ge2^{84}50^{133}$, an exact integer
comparison that holds, and the left side increases with $K$.

*Case $5n<8K$ and $K>\mathrm{cap}$.* By the sector bound above,
$\Lambda>2^{-18433}K^{-14/3}$, and $\log_2K>327681$. First,
$2^{-18433}K^{-14/3}>2^{-9}K^{-14}$ is $K^{28/3}>2^{18424}$, which
holds since $28\cdot327681>3\cdot18424$. Second,
$n^{-133/10}<(\tfrac{79}{50}K)^{-133/10}<K^{-133/10}$, and
$2^{-18433}K^{-14/3}\ge K^{-133/10}$ is $K^{259/30}\ge2^{18433}$,
which holds since $259\cdot327681>30\cdot18433$.

In every case both inequalities of (c) hold. $\square$

## Remarks

The same shape of bound can come from
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]:
$\Lambda>2^{-53}K^{-25/6}$ implies $\Lambda>n^{-133/10}$ as soon as
$K^{137/15}(79/50)^{133/10}\ge2^{53}$, that is, after raising to the
thirtieth power, $K^{274}79^{399}\ge2^{1590}50^{399}$, which holds at
$K=29$ and beyond. That route uses Dusart's bound on primes in
addition. The two-sided measure of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
$\Lambda>\ln2/(360K^{13.3})$ at every $K\ge1$, which implies the first
bound of (c) but not the second; it rests on Rhin's 1987 Proposition.

The control in the evidence shows why clause (b) needs the digit
clause: at the upper convergent $485/306$ the gap is below
$\ln2/(2K)$, the bound that holds at every fraction that is not a
convergent.

The cycle consequences of the clauses rest on the product identity
$2^A/3^K=\prod_i(1+1/(3x_i))$ for a positive $3x+1$ cycle, which makes
$\Lambda$ positive at its counts. For $3x-1$ the product is below one,
$\Lambda<0$, and nothing here applies.
