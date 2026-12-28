---
name: theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/_proof
desc: |
  log2 x_i = log2 x_0 + h_i + sigma_i with sigma_i rising from 0 to below
  eta, so the log of any ratio of two odd elements is below Delta + eta,
  and the cut at the minimum gives the same for the width. L2439 then
  puts both above log2(12/5).
tags: []
sources: []
created: 2026-12-24T10:01:13Z
updated: 2026-12-26T02:18:02Z
---

# theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/_proof

***

For [[theory/g0_cycles/L14642_no_cycle_in_a_narrow_strip/_index|L14642]]
the proof uses the spread bound of
[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|L2439]] and
the definitions of $\Omega$ in
[[theory/g0_cycles/L11688_seam_paid_window_separation/_index|L11688]]
and of the width in
[[theory/models_computation/L9680_narrow_strip_eventual_cycle_bound/_index|L9680]].
The [exact checks](evidence/main.py) test the two inequalities.

## 1. The walk and the correction

Take the notation of the card, with indices of $x_i$ read modulo $K$.
From an odd element $x_i$ the map $T$ takes one step to $(3x_i+1)/2$
and then $a_i-1$ halvings, so $2^{a_i}x_{i+1}=3x_i+1$. Taking
logarithms,
$$
 \log_2x_{i+1}=\log_2x_i+\theta-a_i+\log_2\Bigl(1+\frac1{3x_i}\Bigr).
$$
Summing from 0 to $i-1$ gives, for $0\le i\le K$,
$$
 \log_2x_i=\log_2x_0+h_i+\sigma_i,\qquad
 \sigma_i=\sum_{j<i}\log_2\Bigl(1+\frac1{3x_j}\Bigr).
$$
The terms of $\sigma$ are positive, so $\sigma_0=0$ and $\sigma_i$
increases strictly with $i$. At $i=K$, $x_K=x_0$ and
$h_K=K\theta-A=-\eta$, so $\sigma_K=\eta$. Hence $0\le\sigma_i<\eta$
for $0\le i<K$.

## 2. Clause (a)

Let $X=x_c$ and $z=x_b$ with $0\le b,c<K$. Then
$$
 \log_2\frac Xz=(h_c-h_b)+(\sigma_c-\sigma_b)
 <\Delta+\eta=\Omega,
$$
since $h_c-h_b\le\Delta$, $\sigma_c<\eta$ and $\sigma_b\ge0$. The
listing was arbitrary, so this holds for every starting element.

## 3. Clause (b)

Let $x_0=z$, so $b=0$ and $\sigma_0=0$. Section 1 gives
$h_c=\log_2(X/z)-\sigma_c>\log_2(X/z)-\eta$, and $h_K=-\eta$. So
$$
 W\ge h_c-h_K>\log_2(X/z).
$$

## 4. Clause (c)

The odd elements of a cycle of $T$ form a cycle of the map
$x\mapsto\mathrm{oddpart}(3x+1)$, and the cycle $\{1,2\}$ gives the
fixed point 1. So L2439 applies to every other cycle and gives
$5X>12z$, that is $\log_2(X/z)>\log_2(12/5)$. Since
$(12/5)^4=20736/625>32=2^5$, $\log_2(12/5)>5/4>11/10$. With clauses
(a) and (b), $\Omega>5/4$ and $W>5/4$. So $\Omega<11/10$ and
$W\le5/4$ both fail for every cycle of $T$ other than $\{1,2\}$.
$\square$

## 5. Remarks

Section 1 uses only that the added term is positive, so clauses (a)
and (b) hold for every positive cycle, integer or rational, of
$x\mapsto(3x+q)/2^{a}$ with $q>0$, with $1/(3x_j)$ replaced by
$q/(3x_j)$. For $3x-1$ the terms are negative. Clause (a) fails on
the cycles through 5 and 17. Clause (b) still holds on each of them.
Indeed, starting at $z$ and reaching $X$ at $c>0$ gives
$\log_2(X/z)=h_c+\sigma_c<h_c\le W$ since $h_0=0$. In the two
examples $2^{h_c}=3/2>7/5$ and $2^{h_c}=729/128>91/17$.
Clause (c) uses integrality
through L2439: the rational cycle of $3x+1$ with clocks
$(2,1,2,1,2)$, whose elements have denominator 13, has spread
$557/319<12/5$, $\Omega<11/10$ and $W\le5/4$.
