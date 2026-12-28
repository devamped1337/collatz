---
name: research/models_computation/tao_power_rate/consecutive_depths
title: Fast odd returns at consecutive depths
desc: |
  With the same excess cutoff at two depths, the difference
  of the endpoint weights has an absolute sum error of order
  at most n^(-1/3) against the transported signed sources.
  A one-sided test along fixed starts detects both extra cycles
  and escape. One residue modulo a power of three suffices.
tags: []
sources: []
created: 2026-12-24T05:27:03Z
updated: 2026-12-24T05:27:03Z
---

# Fast odd returns at consecutive depths

***

Compare the reciprocal weights at the same endpoint after $n$
and $n+1$ odd returns. Allow two more shortcut steps at the
second depth. Along the endpoints of any fixed start, the
difference has a limit. Each component missing one gives a
strictly positive limit for some start in that component.

## The finite sums

On positive odd integers put
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 G_k(x)=\sum_{j<k}g(S^jx),\qquad D_k(x)=2k-G_k(x).
$$
For $n\ge1$ fix $m=\lceil n^{2/3}\rceil$ and use it at both
$k=n$ and $k=n+1$. Define
$$
 L_{k,m}(y)=\sum_{\substack{0<x<4^k,\ x\ {\rm odd}\\
                       S^kx=y,\ D_k(x)\ge m}}\frac1x,\qquad
 \Delta_n(y)=[y>1]\big(L_{n+1,m}(y)-L_{n,m}(y)\big).
$$
These are the [[research/models_computation/tao_power_rate/endpoint_duration|fast return weights]]
summed over durations, with no condition on the product.
Even when $\lceil(n+1)^{2/3}\rceil$ increases, the excess
cutoff in the sum at depth $n+1$ stays at $m$.

For each fixed positive odd $z$ the limit
$\ell(z)=\lim_n\Delta_n(S^nz)$ exists. All positive integers
reach one if and only if
$$
             \liminf_{n\to\infty}\Delta_n(S^nz)\le0
             \quad\text{for every positive odd }z.             \tag{1}
$$
One may restrict $z$ to any one prescribed residue modulo
$3^b$ for any fixed integer $b\ge0$. The subsequence used for
the upper bound may depend on $z$.

## The signed sources

Use arrays on positive odd sites and nonnegative durations.
Write $P$ for transport from $(x,v)$ to $(Sx,v+g(x))$,
$A$ for the same transport with multiplier $3x/(3x+1)$,
and $C$ for addition to the duration of an independent gap
of law $\Pr(g=a)=2^{-a}$, $a\ge1$. Set
$$
 \begin{aligned}
 U_0(x,v)&=[v=0]/x,\qquad U_i=A^iU_0,\qquad B_0=U_0,\\
 B_i(x,v)&=[x>3^{i-1}]\,(U_i-CU_{i-1})(x,v)\quad(i\ge1),\\
 \sigma_i&=PB_i-B_{i+1}-[i=0]CU_0,\qquad
 F_k=\sum_{i=0}^k C^{k-i}B_i .
 \end{aligned}
$$
By [[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_proof|L14365 (6) and (7)]],
with all indices nonnegative,
$$
 \begin{aligned}
 P^kU_0&=F_k+\sum_{i+t+r=k-1} C^rP^t\sigma_i,\\
 \sum_{i,x,v} (1+i+v+\log_2 x)^3|\sigma_i(x,v)|&<\infty .
 \end{aligned}                                                   \tag{2}
$$
For each component $E$ under eventual meeting at possibly
different times, the same source formula gives
$\sum_{x\in E}\sum_{i,v}\sigma_i(x,v)=c d_E$, where the restriction
is on $x$ alone, $c=\tfrac12\ln(4/3)$ and $d_E$ is the relative
natural density among odd integers. This density is positive by
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133 for nonempty invariant sets]],
applied to all starts with odd part in $E$. Removing the even
starts, which are the doubles of members of that set, gives
the same relative density on odds.

Define a signed mass on odd sites by
$$
 J_n(y)=[y>1]\sum_{i=0}^n\sum_{x,v}
                      [S^{n-i}x=y]\sigma_i(x,v).
$$
We show
$$
                 \sum_y|\Delta_n(y)-J_n(y)|\ll n^{-1/3}.       \tag{3}
$$

## The range of endpoints

Let $H_r$ sum $r$ independent gaps, $H_0=0$. In (2) retain
durations at most $2k-m$ and sites $1<y\le2^{3k}$.
The absolute mass of the retained $F_k$ is
$$
 \ll k(k+1)\Pr(2k-H_k\ge m)\ll n^2\exp(-a m^2/n)
$$
for some $a>0$, by
[[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_proof|L13800 (8) and the gap tail bound]].
The same exponential estimate for the probability holds for
$|2r-H_r|\ge m$ uniformly in $0\le r\le n+1$, by using a
small constant times $\pm m/n$ in exponential Markov.

Every start $x<4^k$ has $S^k x\le2^k x<2^{3k}$.
Conversely $3^kx\le2^{G_k(x)}S^kx$ implies $x<4^k$ for
retained paths with $y\le3^k$. Thus imposing the start cutoff
on the retained positive array costs at most its mass on
$y>3^k$. Any term of the source sum there requires
$2^k x\ge S^t x>3^k$ for its source site $x$. By (2) this
costs $O(k^{-2})$ in absolute sum, since each source occurs
at most $k$ times and $\log_2 x>k\log_2(3/2)$. This estimate
also allows extension of the source sum to every $y>1$.
Consequently at each depth we may use just the duration
restriction and $y>1$ in the source sum, at cost $O(n^{-2})$.

## The difference for one source

For a unit at $(x,v)$ in $\sigma_i$ and $0\le t\le k-1-i$,
put $r=k-1-i-t$. At $y=S^t x>1$ its coefficient is
$$
        \Pr\big(2r-H_r\ge m-2(i+1)+v-D_t(x)\big).              \tag{4}
$$
All sums of absolute errors below can be taken first over
$t$ and then against $|\sigma_i(x,v)|$. The unweighted cost
per source for the two depths and $J_n$ is at most $2n+2$,
so by (2) discarding $i+v+\log_2 x>m$ costs $O(nm^{-3})$.

For the remaining sources, $S^t x>1$ implies that every
departure before $t$ is at least three. Multiplying the bounds
$3u+1\le(10/3)u$ gives
$$
 D_t(x)\ge\beta t+\log_2(S^t x/x),\qquad
                         \beta=2-\log_2(10/3)>0 .
$$
Hence for $t\ge 3m/\beta$ the threshold in (4) is at most
$-m$. Both coefficients then differ from one by
$O(\exp(-a m^2/n))$ when both occur. The extra term at depth
$n+1$ has $t=n-i\ge3m/\beta$ for large $n$ and $r=0$.
It contributes exactly the unit in $J_n$ if its endpoint
exceeds one.

For $t<3m/\beta$ the two coefficients have the same threshold
and use $r=n-1-i-t$ and $r+1$, with $r\ge n/2$ for large $n$.
By [[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_proof|L13800 (9) for centered gap sums]],
the laws of $2r-H_r$ and $2(r+1)-H_{r+1}$ differ in absolute
sum by $O(1/r)$. Summing the resulting errors in (4) costs
$O(m/n)$ per source. The later terms cost
$O(n\exp(-a m^2/n))$. The finite absolute mass in (2) now gives
(3).

## Limits along fixed starts

Group positive odds by the relation $x\sim z$ if $S^j x=S^j z$
for some common $j\ge0$. A meeting persists at every later
date, so this is an equivalence relation. The map $S$ induces
a bijection $s$ on the classes, as in
[[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_proof|the class transport of L13833]].
Indeed injectivity follows by adding one step to a meeting.
Each class contains an odd site $u$ prime to three since
$S(4x+1)=Sx$ and one of $x,4x+1$ is prime to three.
Such a $u$ has an odd predecessor $(2^a u-1)/3$ by choosing
$a=1$ or $2$ to make the division integral.

Write $[x]_\sim$ for the class of $x$. If $z$ misses one,
then for each fixed $(i,x,v)$ the indicator
$[n\ge i,\ S^{n-i}x=S^n z]$ tends to
$\mathbf{1}_{[x]_\sim=s^i[z]_\sim}$, since it tests a common date
for $x$ and $S^i z$. By (2), dominated convergence in $J_n$
and the uniform coordinate error from (3) give
$$
 \ell(z)=\sum_{i,x,v}\sigma_i(x,v)
                {\bf1}_{s^{-i}[x]_\sim=[z]_\sim}.              \tag{5}
$$
For $z$ reaching one the difference is eventually zero.
In a component $E$ missing one, choose one representative
$z_C$ in each class $C$ of $E$. Each source in $E$ occurs
exactly once in the sum of (5) over these representatives,
since $s$ permutes the classes within $E$. Other sources
never occur. Absolute convergence in (2) therefore gives
$$
                     \sum_{C\subset E}\ell(z_C)=c d_E>0 .
$$
This holds for the finite set of classes on a cycle and for
the countable set in an escaping component. At least one
limit in each such component is positive, proving (1).

Finally the $j$th iterate of $x\mapsto4x+1$ at $z$ is
$z+(3z+1)(4^j-1)/3$. All these starts have the same first
odd return. For $j>k\ge0$ the difference of the two starts
has three-adic valuation $v_3(j-k)$, since
$v_3(4^h-1)=1+v_3(h)$ for $h>0$. The latter identity follows
by cubing, which increases the valuation by one, and taking
powers prime to three, which preserves it. Thus $0\le j<3^b$
gives every residue modulo $3^b$ with the same limit.
This proves the residue restriction. The upper bound in (1)
for those fixed starts remains open.
