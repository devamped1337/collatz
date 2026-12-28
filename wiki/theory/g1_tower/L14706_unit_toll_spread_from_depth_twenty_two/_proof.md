---
name: theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/_proof
desc: |
  Bound the positive sum of L14465 from below by L13505 (b) in
  place of L328, then repeat the subtraction of L14465 and its
  asymptotic argument with the exponent 25/6.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/_proof

***

Use the notation of
[[theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/_index|L14706]],
with $Q=3^d$ and $N=\sum_{i<t}K_i$. From the
[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_proof|proof of L14465]]
the following are used; none of them uses L328 or L10772.

* Section 2, equation (3) without its left side:
  $$
   0<N\ln2-dt\ln3=\sum_{i<t}\ln\Bigl(1+\frac1{Qm_i}\Bigr)
   <\frac1Q\sum_{i<t}\frac1{m_i}\le\frac t{QM}. \tag{1}
  $$
* From the word count (2): $\log_2X>(D/\log_2(eD))\log_2t-D-1$.
* For $t>1$, from the fixed cut: $D\log_2t/\log_2(eD)<L+\log_2R$ and
  $L\le1+\log_2M+\log_2R$.
* From the ordering of the banks: $\sum_{i<t}1/m_i=O(1+\ln t)$, with
  constants independent of $h$ and the cycle.

## 1. The bounds on M and R

The middle of (1) is positive, so
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
(b) at $n=N$ and $K=dt$ gives
$N\ln2-dt\ln3>2^{-53}(dt)^{-25/6}$. With (1),
$M<2^{53}(dt)^{25/6}t/Q$, that is
$$
 \log_2M<\tfrac{25}6\log_2d+\tfrac{31}6\log_2t-D+53 .
$$
Subtracting this from the bound on $\log_2X$,
$$
 \log_2R>\Bigl(\frac D{\log_2(eD)}-\frac{31}6\Bigr)\log_2t
 -\frac{25}6\log_2d-54=J'.
$$
For $t>1$ the fixed cut gives
$D\log_2t/\log_2(eD)<1+\log_2M+2\log_2R$, and the bound on
$\log_2M$ gives $2\log_2R>J'+D$.

## 2. The sign of the coefficient

$D/\log_2(eD)>31/6$ is $6D>31\log_2(eD)$, that is
$2^{6D}=3^{6d}>(eD)^{31}$. The function $x\mapsto x/\log_2(ex)$
has derivative $\ln x/(\ln2\,\log_2(ex)^2)>0$ for $x>1$, and $D$
increases with $d$, so it suffices to treat $d=22$. There
$e<11/4$, from the exponential series with its tail after $1/4!$
bounded by a geometric series of ratio $1/5$, and $\log_23<8/5$,
from $3^5<2^8$, give $eD<(11/4)\cdot22\cdot(8/5)=484/5$. And
$3^{132}5^{31}>484^{31}$, so $3^{132}>(eD)^{31}$.

At $d=21$, $e>2718/1000$ and $\log_23>15849/10000$, from
$3^{10000}>2^{15849}$, give $(eD)^{31}>(2.718\cdot21\cdot1.5849)^{31}>3^{126}$,
so the coefficient is negative.

## 3. The asymptotics

By (1), L13505 (b), $M\ge1$ and the bound on $\sum1/m_i$,
$$
 2^{-53}(dt)^{-25/6}<\frac{O(1+\ln t)}{3^d},\qquad
 \tfrac{25}6(\ln d+\ln t)>d\ln3-O\bigl(\ln(2+\ln t)\bigr).
$$
If $\ln t>d$, the bound on $\ln t$ holds since $(6/25)\ln3<1$.
Otherwise $\ln(2+\ln t)=O(\ln d)$, and
$\ln t\ge\frac6{25}d\ln3-O(\ln d)$.

For $d\ge22$ the coefficient
$D/\log_2(eD)-31/6=d\ln3/\ln(eD)-31/6$ is positive, so multiplying
the bound on $\ln t$ by it keeps the direction. From $\log_2R>J'$,
$$
 \ln R>\Bigl(\frac{d\ln3}{\ln(eD)}-\frac{31}6\Bigr)
 \Bigl(\frac6{25}d\ln3-O(\ln d)\Bigr)-O(\ln d)
 =\frac{6(\ln3)^2}{25}\frac{d^2}{\ln(eD)}-O(d),
$$
since $d\ln d/\ln(eD)=O(d)$. The constants do not depend on $h$ or
the cycle. ∎
