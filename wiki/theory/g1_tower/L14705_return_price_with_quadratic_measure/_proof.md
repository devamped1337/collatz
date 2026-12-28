---
name: theory/g1_tower/L14705_return_price_with_quadratic_measure/_proof
desc: |
  Bound x = N - S log2 3 from below by Corollary 6.2 of L13505
  or by L13505 (b), and insert it in the telescoping bound and
  the two consequences of L3803.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g1_tower/L14705_return_price_with_quadratic_measure/_proof

***

Use the notation of
[[theory/g1_tower/L14705_return_price_with_quadratic_measure/_index|L14705]].
From the
[[theory/g1_tower/L3803_uniform_floor_return_price/_proof|proof of L3803]]
the following are used; none of them uses L328.

* On a return, $\Lambda\in(0,1)$ and $x=N-aS>0$, and
  $$
   \Lambda\le\sum_{i<r}\frac{2^{-\theta K_i}}{m_{i+1}}. \tag{1}
  $$
* For $0<x\le1$, $1-2^{-x}\ge x\ln2/2$; for $x>1$, $\Lambda>1/2$.
* If the $r$ terminal banks are distinct,
  $\sum_i1/m_{i+1}\le H_r$, so $\Lambda\le2^{-\theta\kappa}H_r$.

## 1. The lower bounds for Lambda

Note $x\ln2=N\ln2-S\ln3>0$.

*For $S\le2^{8192}$.* Corollary 6.2 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]]
gives $x=S(N/S-a)>1/(8230S)$. If $x\le1$, then
$\Lambda\ge x\ln2/2>\ln2/(16460S)$. If $x>1$, then
$\Lambda>1/2>\ln2/(16460S)$.

*For every $S$.*
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
(b), at $n=N$ and $K=S$, gives $x\ln2>2^{-53}S^{-25/6}$. If $x\le1$,
then $\Lambda\ge x\ln2/2>2^{-54}S^{-25/6}$. If $x>1$, then
$\Lambda>1/2>2^{-54}S^{-25/6}$.

## 2. The edge bound

Write the lower bound as $\Lambda>1/(cS^\beta)$, with
$(c,\beta)=(16460/\ln2,1)$ in (1) and $(2^{54},25/6)$ in (2). By
(1) the largest of the $r$ summands is at least $\Lambda/r$, so some
edge has
$$
 2^{-\theta K_i}/m_{i+1}>\frac1{rcS^\beta},\qquad
 \theta K_i+\log_2m_{i+1}<\log_2r+\beta\log_2S+\log_2c .
$$
Here $\log_2(16460/\ln2)<14.54$ and $\log_22^{54}=54$.

## 3. The least clock

Every $K_i\ge h$, so $r\le N/h$. Since $x>0$, $S<N/a$. At the edge
of section 2, $m_{i+1}\ge1$ and $K_i\ge\kappa$, so
$$
 \theta\kappa<\log_2N-\log_2h+\beta(\log_2N-\log_2a)+\log_2c .
$$
In (1) this is $2\log_2N-\log_2h+\log_2(16460/(a\ln2))$, and
$a\ln2=\ln3$, so the constant is $\log_2(16460/\ln3)<13.88$. In (2)
it is $\frac{31}6\log_2N-\log_2h+54-\frac{25}6\log_2a$, and
$54-\frac{25}6\log_2a<51.24$ because $a>15849/10000$, from
$3^{10000}>2^{15849}$, and $2^{16.56}<(15849/10000)^{25}$.

## 4. Distinct banks

If the terminal banks are distinct, $\Lambda\le2^{-\theta\kappa}H_r$,
so $\theta\kappa\le\log_2H_r-\log_2\Lambda<\log_2H_r+\beta\log_2S+\log_2c$,
which is the last bound of (1) and of (2). ∎

## 5. Remarks

The exact constant of the least-clock bound in (1) is
$\log_2(16460/\ln3)=13.87098\ldots$, so the rounding to two decimals
must go up to $13.88$. The
[[theory/g1_tower/L14705_return_price_with_quadratic_measure/evidence/_index|evidence]]
checks both $16460/\ln3<2^{13.88}$ and $16460/\ln3>2^{13.87}$ with
rational bounds for $\ln3$.
