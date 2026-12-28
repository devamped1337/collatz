---
name: research/models_computation/tao_power_rate/minimum_cycle_mass
title: First visits at a cycle minimum by logarithmic correction
desc: |
  At every odd depth, first visits staying above the cycle minimum
  carry reciprocal mass at least a constant times the length of each
  initial correction interval through the available part of one lap.
  Allowing earlier visits extends the bound through all available laps.
tags: []
sources: []
created: 2026-12-24T08:34:09Z
updated: 2026-12-24T08:34:09Z
---

# First visits at a cycle minimum by logarithmic correction

***

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers and write
$S$ for the next odd site. Suppose a cycle has minimum $z>1$,
shortcut period $P$ and $k$ odd sites. Read its odd sites
backwards from $y_0=z$, so $Sy_{i+1}=y_i$ and $y_{i+k}=y_i$.
Put
$$
 b(v)=\ln(1+1/(3v)),\qquad h_i=\sum_{r=1}^i b(y_r),\qquad
 H_d(x)=\sum_{j=0}^{d-1}b(S^jx).
$$
Multiplying the step ratios around a lap gives
$h_{i+k}-h_i=h_k=P\ln 2-k\ln 3$.

At integer depth $d\ge1$ let $F_d(z;I)$ sum $1/x$ over positive
odd $x$ with $S^dx=z$, $H_d(x)\in I$ and $S^jx>z$ for $0\le j<d$.
Write $V_d(z;I)$ for the same sum allowing $S^jx\ge z$.
With absolute constants,
$$
 \begin{aligned}
 F_d(z;(0,s))&\gg s &&(0<s\le h_{\min(k,d)}),\\
 V_d(z;(0,s))&\gg s &&(0<s\le h_d).
 \end{aligned}                                                   \tag{1}
$$
The [[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_proof|lap sum in L14193, Section 3]]
discounts visits over depths and averages the inverse offset.
Section 5 there also gives a fixed-depth lower bound for
first visits in a range of late depths, using off-cycle parents.
Here the correction cutoff may be arbitrarily small, and the
bound includes positive depths shorter than a lap.

## Entering at a prescribed site

Fix $0\le i<d$ and $0<t\le h_{i+1}-h_i$. We give mass $\gg t$
in $(h_i,h_i+t)$ for $V_d$, also for $F_d$ if $i<k$.

Fix an admissible tilt $\sigma>0$ from the
[[research/models_computation/tao_power_rate/minimum_increments|strict arrival lower bound through the first visit]].
At every odd $u$ prime to three and every odd return count $j\ge0$,
strict arrivals from odd starts have total reciprocal weight $\gg1/u$.
On such an arrival each site $r$ shortcut steps before $u$ exceeds
$2^{\sigma r}u$ for $r\ge1$. The empty arrival is allowed.

Put $A=\sum_{r\ge0}2^{-\sigma r}$. Choose an odd predecessor
$$
 u=(2^g y_i-1)/3,\qquad 3\nmid u,\qquad A/t\le u\ll A/t .
$$
Indeed $t\le b(y_{i+1})<1/(3y_{i+1})$ and
$y_i\le(3y_{i+1}+1)/2$, so $y_i<A/t$. Start with the least
positive $g$ satisfying $2^g y_i\ge 3A/t+1$. Among this and the
next five exponents, three give an integer since $3\nmid y_i$.
Their powers of two differ successively by a factor four, of
order three modulo nine. Exactly one gives $3\mid u$.
This proves the claimed size bounds. In particular $u>y_{i+1}$,
so $u$ lies off the cycle.

Take strict arrivals at $u$ with $d-i-1$ odd returns and append
the step to $y_i$ and the $i$ returns along the cycle to $z$.
Before entry all sites exceed $z$. When $i<k$ the terminal visit
to $z$ is the first. The cycle contributes exactly $h_i$, and
the earlier departures, including $u$, give
$$
 0<H_d(x)-h_i\le \frac1{3u}\sum_{r\ge0}2^{-\sigma r}
                   \le t/3 .
$$
Their starts carry weight $\gg1/u\gg t$. Summing over the disjoint
intervals $(h_i,h_{i+1})$ up to $s$, with the last one shortened
as needed, proves (1).

## The increment at the minimum

For the [[research/models_computation/tao_power_rate/minimum_increments|minimum increments (1), (7) and (8)]]
with $m=\lceil n^{2/3}\rceil$, we obtain
$$
 P_n(z)\gg h_{\min(k,n+1)}
 \quad(z\le 2^{c_0m},\ n\text{ sufficiently large}),\qquad
 w_z\gg P\ln 2-k\ln 3 .
$$
Indeed the unrestricted first visit weight dominates the first
sum in (1) at its largest cutoff. The cycle never descends below
$z$, so (8) applies, and taking the limit at fixed $z$ gives the
second bound. This only charges starts whose minimum is $z$.
The estimate leaves open whether any such cycle exists.
