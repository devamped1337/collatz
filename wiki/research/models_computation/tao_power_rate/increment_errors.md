---
name: research/models_computation/tao_power_rate/increment_errors
title: Summing the error in increments at a minimum
desc: |
  On a dyadic block the absolute error in the first visit
  formula sums to at most a constant times the square root
  of the depth. For finite descent the errors are summable
  even with a logarithmic weight.
tags: []
sources: []
created: 2026-12-24T08:33:01Z
updated: 2026-12-24T08:33:01Z
---

# Summing the error in increments at a minimum

***

In the [[research/models_computation/tao_power_rate/minimum_increments|first visit formula (7)]]
the threshold for the centered gap sum moves with the depth.
For each fixed suffix and duration offset the error is
concentrated near a single threshold crossing. Summing first
in depth saves a logarithm on each dyadic block.

## The two cutoffs

For positive odd $x$ let $Sx$ be the odd part of $3x+1$ and put
$$
 D_k(x)=2k-\sum_{0\le i<k}v_2(3S^ix+1).
$$
Take odd $z>1$ prime to three. For $n\ge3$ use
$m=\lceil\sqrt n\ln n\rceil$ at both depths and write
$$
 B_{k,m}(z)=\sum_{\substack{0<x<4^k,\ x\ {\rm odd}\\
                D_k(x)\ge m,\ \min_{0\le i\le k}S^ix=z}}\frac1x,
 \qquad P_n(z)=B_{n+1,m}(z)-B_{n,m}(z).
$$
Let $L=L_z$ be the least positive integer with
$S^Lz<z$, or infinity if there is none. For $d\ge0$ let $F_d$
sum $1/x$ over positive odd $x$ with $S^dx=z$ and $S^ix>z$
for $0\le i<d$. Write $F_d^*$ for the same sum with $x<4^d$.
In particular $F_0^*=0$. Set both sums to zero for negative
indices including $-\infty$.

For $A=F$ or $F^*$ put
$$
                 R_n(A)=P_n(z)-A_{n+1}+A_{n+1-L}.
$$
For some absolute $\eta>0$, uniformly in $z$ and integers $N\ge3$,
$$
 \sum_{N\le n<2N}|R_n(A)|
       \ll z^{-\eta}\min\left(\sqrt N,\frac L{\ln N}\right).     \tag{1}
$$
When $L<\infty$ we also have
$$
 \sum_{n\ge3}\big((\ln n)|R_n(A)|+|P_n(z)|\big)
                   \ll Lz^{-\eta}.                              \tag{2}
$$
The logarithmic weight in (2) requires control across blocks.

## A binomial difference

Let $H_j$ sum $j$ independent gaps of masses $2^{-g}$ at
integers $g\ge1$. For integer $t$ write
$C_j(t)=\Pr(2j-H_j\ge t)$. For $j\ge1$ and $t\le j+1$,
$$
 C_{j+1}(t)-C_j(t)
       =\frac{t-1}{4j}\Pr(\operatorname{Bin}(2j-t,1/2)=j-1).    \tag{3}
$$
The gaps are waiting times between successive successes,
so $C_j(t)$ asks for at least $j$ successes in $2j-t$
fair trials. Adding two trials and raising the target by one
gains a quarter of the mass at $j-1$ and loses a quarter
of that at $j$. The ratio of the latter mass to the former
is $(j-t+1)/j$. For $t>j+1$ both probabilities on the left
are zero.

For $n/4\le j\le n$, $t=m-d$ and any integer $d$, this gives
$$
 |C_{j+1}(t)-C_j(t)|\ll
 W_n(d):=\frac1n\exp\left(-c(\ln n-d/\sqrt n)^2\right)+e^{-cn}  \tag{4}
$$
with absolute $c>0$. For $-n\le t\le j+1$ the number of trials
is comparable to $n$ for large $n$. The binomial mass is
$O(n^{-1/2}\exp(-c'(t-2)^2/n))$, by the central binomial
bound and multiplying the successive mass ratios out from
the center. Absorb $|t-1|/\sqrt n$ and the rounding of $m$
by decreasing the exponent constant. For $t<-n$ the site
$j-1$ lies below the mean by a fixed fraction of the trial
count, so the binomial tail absorbs the prefactor in (3).

Uniformly in $d$,
$$
 \sum_{N\le n<2N}W_n(d)\ll\frac1{\ln N},\qquad
 \sum_{n\ge3}(\ln n)W_n(d)\ll1.                                 \tag{5}
$$
Indeed outside
$$
       \tfrac12\sqrt N\ln N\le d\le 6\sqrt N\ln N
$$
the absolute value of $\ln n-d/\sqrt n$ on the block is at
least $(\ln N)/2$. Such blocks cost $O(\exp(-c''\ln^2 N))$
each. Inside this range the derivative of $\ln u-d/\sqrt u$
on $[N,2N]$ is at least a constant times $(\ln N)/N$.
Thus each unit interval contains $O(N/\ln N)$ values,
giving the first bound by summing the Gaussian over unit
intervals. For fixed $d$ only boundedly many dyadic blocks
are inside the range, since $\sqrt N\ln N$ grows by at least
a factor $\sqrt2$ at each doubling. This gives the second bound.

## Cut through the first visit

Use $T(2u)=u$, $T(2u+1)=3u+2$ and a fixed tilt
$0<\sigma\le1/128$ as in the
[[research/models_computation/tao_power_rate/minimum_increments|cut through the first visit and the uniform lower bound for units]].
Retain the starts $a$ counted in some $F_l$ with
$2^{\sigma t}T^ta\ge a$ through that visit. Write $l=l(a)$.
By the [[research/models_computation/tao_power_rate/fixed_minimum|cut count (4)]],
choosing $\eta$ small enough,
$$
        \sum_{a\ge R}\frac1a\ll \max(z,R)^{-2\eta}
                            \le z^{-\eta}R^{-\eta}\quad(R\ge1).   \tag{6}
$$
All sums over $a$ use these retained starts.

Let $K_{a,j}(h)$ sum $a/x$ over odd starts arriving at $a$
in $h$ steps with $j$ odd departures and
$T^ix>2^{\sigma(h-i)}a$ for $0\le i<h$. Include the empty
arrival. With $p_j$ the law of $H_j$, the
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|strict arrival tail (6) for arbitrary targets]]
gives
$$
 K_{a,j}=\sum_{i=0}^j E_{a,i}*p_{j-i},\qquad
 \sum_{i,h:\ h\ge u}|E_{a,i}(h)|\ll(1+u)^{-8},                  \tag{7}
$$
where convolution is in duration and $E_{a,i}$ vanishes for
$h<i$. Put $e_{a,i}=\sum_h E_{a,i}(h)$ and
$b_{a,j}=\sum_h K_{a,j}(h)=\sum_{0\le i\le j}e_{a,i}$,
extending both by zero at negative indices.

Cutting at the earliest tilted minimum through the first
visit gives $F_d=\sum_a b_{a,d-l}/a$. A suffix of $r$ returns
from the cut gives minimum $z$ exactly for $l\le r<l+L$.
Hence
$$
 F_{n+1}-F_{n+1-L}
     =\sum_a\frac1a
       \sum_{\substack{l\le r<l+L\\r\le n+1}}e_{a,n+1-r}.        \tag{8}
$$
For finite $L$, summing the absolute values in (8) over $n$
costs $O(Lz^{-\eta})$ by (6) and (7).

## Compare at a fixed suffix

Discard $a>2^m$ from both rows and (8) at total cost
$O(nz^{-\eta}2^{-m\eta})$ by (6) and $b_{a,j}\ll1$.
For each remaining suffix in the row at $k$ put $q=k-r\ge0$.
Its coefficient before division by $a$ is
$$
          \sum_{h:\ 2q-h\ge m-D_r(a)}K_{a,q}(h).                 \tag{9}
$$
Indeed $x\le a2^h/3^q\le4^k$ by the restriction and $D_r(a)\le r$,
and equality with $4^k$ is impossible for odd $x$.

For a sufficiently large absolute $C$ and $r\ge Cm$ the
product of the odd step ratios gives
$$
 D_r(a)\ge(2-\log_2(10/3))r+\log_2(S^ra/a)\ge 2m .
$$
Replacing (9) by $b_{a,q}$ costs
$O(m^{-8}+\exp(-c m^2/n))$. Indeed offsets $h'>m/2$ in (7)
cost $O(m^{-8})$. At smaller offsets a loss requires
$H_{q-i}-2(q-i)>m/2$, bounded by exponential Markov at a
small multiple of $m/n$ since the centered gap has log moment
generating function $O(u^2)$ near zero. Subtraction now
gives the term in (8), including $r=n+1$ for large $n$.

For $r<Cm$ and large $n$ both rows occur whenever the suffix
is admissible. Terms with $i>n/4$ in (7) and the corresponding
term $e_{a,n+1-r}$ of (8) cost $O(n^{-8})$ per suffix.
At each remaining $(i,h')$ the restriction in (9) becomes
$2(q-i)-H_{q-i}\ge m-D_r(a)-2i+h'$. Thus the two rows
use $C_j(t)$ and $C_{j+1}(t)$ respectively with
$$
         j=n-r-i\ge n/4,\qquad d=D_r(a)+2i-h',\qquad t=m-d.
$$
Thus
$$
 |R_n(F)|\ll z^{-\eta}n^{-3}
   +\sum_a\frac1a\sum_{\substack{l\le r<l+L\\ r<Cm}}
       \sum_{i,h'}|E_{a,i}(h')| W_n(D_r(a)+2i-h').               \tag{10}
$$
Here the large suffix errors sum to
$O(z^{-\eta}n(m^{-8}+\exp(-c m^2/n)))=O(z^{-\eta}n^{-3})$.
For bounded $n$ enlarge the constant using (6) and (7).

On $[N,2N)$ each $a$ uses at most
$O(\min(L,\sqrt N\ln N))$ distinct $r$. At fixed $a,r,i,h'$
the argument of $W_n$ is independent of $n$. The first bound
in (5) gives (1) by (6) and (7), with the remainder costing
$O(z^{-\eta}N^{-2})$. For finite $L$ use the second bound
in (5) over all $n$ for each of the $L$ suffix lengths.
Together with (8) this proves (2).

## Truncating the starts

For $d\ge0$,
$$
             0\le F_d-F_d^*\ll z^{-\eta}(1+d)^{-8}.              \tag{11}
$$
For $d\ge1$ discard $a>2^{d/2}$ by (6). For $j=d-l\ge0$
and $h\le2j+d/2$ we have
$$
             x\le a2^h/3^j\le2^d(4/3)^j<4^d .
$$
Longer arrivals cost $O((1+d)^{-8})$ before division by $a$,
using (7) with offsets above $d/4$ discarded and an exponential
gap tail at smaller offsets. The case $d=0$ follows from (6).

In (1) the term at $d=n+1$ costs $O(z^{-\eta}N^{-7})$.
The same holds for $d=n+1-L$ if $L\le N/2$. For larger finite
$L$ summing (11) over all $d\ge0$ costs $O(z^{-\eta})$,
absorbed by (1). In (2) the shifted term has
$\ln n\le\ln(d+L+1)$ when $d\ge0$, so (11) costs at most
$O(z^{-\eta}\ln(2+L))$. This proves both bounds for $F^*$.

For each fixed $z$, (2) gives absolute summability of the
increments on finite descent. If $L=\infty$, the
[[research/models_computation/tao_power_rate/minimum_increments|survival lower bound (8)]]
instead gives $P_n(z)\gg1/z$ for all large $n$. In this case
(1) bounds the mean absolute deviation from $F_{n+1}^*$ by
$O(z^{-\eta}/\sqrt N)$. The pointwise formula (7) of that
page and (11) give $P_n(z)/F_{n+1}^*\to1$. To exclude a
permanent minimum one still needs an independent bound
forcing a fixed relative deficit along some subsequence.
