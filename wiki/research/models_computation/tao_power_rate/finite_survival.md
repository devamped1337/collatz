---
name: research/models_computation/tao_power_rate/finite_survival
title: Fast odd returns and survival from a finite set of minima
desc: |
  Bound the reciprocal mass of fast returns above and below by
  finite sums over tilted minima avoiding one for a prescribed
  number of returns. Large minima cost a power of their cutoff.
tags: []
sources: []
created: 2026-12-24T05:32:14Z
updated: 2026-12-24T05:32:14Z
---

# Fast odd returns and survival from a finite set of minima

***

Write $T(2x)=x$, $T(2x+1)=3x+2$ and let $S$ be the next odd
site. For odd $x$ write $G_n(x)$ for the shortcut duration of $n$
odd returns and $D_n(x)=2n-G_n(x)$. Put $m=\lceil n^{2/3}\rceil$.
We bound the sum of both signs in the
[[research/models_computation/tao_power_rate/endpoint_duration|endpoint and duration test]],
$$
 L_n=\frac1n\sum_{\substack{0<x<4^n,\ x\ \mathrm{odd}\\D_n(x)\ge m}}\frac1x.
$$
Let $\tau(a)$ be the number of odd returns to the first visit to
one, with value infinity on a miss. In particular $\tau(1)=0$.
For fixed sufficiently small $\sigma>0$ put
$$
 \mathcal H=\{a>0\text{ odd}:2^{\sigma t}T^t a\ge a
                         \text{ for every integer }t\ge0\}.
$$
These are the possible sites of the earliest minimum of
$2^{\sigma t}T^t x$. We call them heads. To test a candidate
$a$ one need only run through $\lceil(\log_2 a)/\sigma\rceil$
shortcut steps.

## Two finite bounds

There are bounded weights $\kappa_a$ comparable to one on heads
prime to three and zero on the others. Write
$$
 W(B,u)=\sum_{\substack{a\in\mathcal H,\ a\le B\\\tau(a)\ge u}}
                   \frac{\kappa_a}{a}.
$$
For $2\le B\le 2^m$ and every $P>0$ we have, uniformly for
large $n$,
$$
 \begin{aligned}
 (1-O(m/n)) W(B,12m)&\le L_n,\\
 L_n&\le (1+O(1/n)) W(B,m/2)+O(B^{-\delta})+O_P(n^{-P}).
 \end{aligned}                                                    \tag{1}
$$
In particular one can use just $1/a$ on the heads prime to
three at the cost of absolute constant factors. These sums test
only finitely many iterates when using $1/a$. The same upper error
$O(B^{-\delta})+O_P(n^{-P})$ bounds the part of $L_n$ with
$\min_{0\le j\le n}S^j x>B$.

One may take any fixed
$0<\delta<1-H_2(1/\log_2 3)$, where $H_2$ denotes binary
entropy, by choosing the tilt small enough. With the finite-place
rational Subspace Theorem and the integer estimates used in
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098, Section 6]],
one can take $\delta=93689/1000000$. The constants can depend on
the chosen tilt and exponent. The estimates do not require a
bound on the time to reach one.

## A path that stays high

We first show that for each fixed $b>0$ and $0\le k\le n$,
$$
 \sum_{\substack{0<x<4^n,\ x\ \mathrm{odd}\\
    S^j x\ge 2^{bm}\ (0\le j\le k)\\ D_k(x)\ge m/4}}\frac1x
       \ll_{b,P} n^{-P}                                          \tag{2}
$$
for every $P>0$. The path has to stay above the cutoff at
every return up to $k$.

Use the operators $P_0,A,C$ of
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_proof|L14365, Section 2]],
writing $P_0$ for the actual step called $P$ there. On pairs of
site and duration it adds the actual gap and moves to the next
odd site. The operator $A$ does this with multiplier $3x/(3x+1)$,
while $C$ adds an independent gap of law $2^{-g}$ for $g\ge1$
without moving the site. Write $U_i=A^i U_0$ with
$U_0(x,v)=[v=0]/x$. Use $B_0=U_0$ and for $i>0$ put
$$
 B_i(y,v)=[y>3^{i-1}]\,(U_i-CU_{i-1})(y,v).
$$
At each fixed $y$, the array $F_j=\sum_{i=0}^j C^{j-i}B_i$
telescopes to $C^{j-l}U_l$ at that site, where
$l=\min(j,\lceil\log_3 y\rceil)$. In particular $F_j\ge0$.
By [[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_proof|L13800 (5), (6) and (8)]],
for signed arrays $\sigma_i$ we have
$$
 \begin{aligned}
 P_0F_j-F_{j+1}&=\sum_{i=0}^j C^{j-i}\sigma_i,\\
 \sum_{i,y,v}(1+i+v+\log_2 y)^a|\sigma_i(y,v)|&<\infty
                                              \qquad(a>0),\\
 \sum_{y\le 2^{4n}}F_j(y,v)&\ll n(j+1)\Pr(H_j=v)\qquad(j\le n),
 \end{aligned}
$$
where $H_j$ is the sum of $j$ independent gaps.

Let $J$ retain only sites at least $2^{bm}$. Start with
$V_0=JU_0$ and put $V_{j+1}=JP_0V_j$. Then
$$
 V_{j+1}-JF_{j+1}
 =JP_0(V_j-JF_j)-JP_0(1-J)F_j
                     +J\sum_{i=0}^j C^{j-i}\sigma_i .
$$
The middle term is nonpositive. The last term is bounded above
by replacing $\sigma_i$ by $|\sigma_i|$. This costs $O_a(m^{-a})$
in total mass by the moment bound since $C$ does not move sites.
The positive operator $JP_0$ cannot increase total mass. Thus
$V_k$ is bounded above by $JF_k$ plus a nonnegative error of
mass $O_a(nm^{-a})$.

For (2) the endpoints are below $2^{3n}$ since $Sx\le2x$.
On the required duration range the cost of $F_k$ is at most
$O(n^2\exp(-c_0 m^2/n))$ for some $c_0>0$, by the geometric
gap bound following L13800 (8). This proves (2) by taking
$a$ large enough.

## Cutting at the earliest tilted minimum

Use $0<\sigma\le1/128$. By
[[theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths/_proof|L14430, Section 1]],
for the indicated choices of $\delta$ one can fix the tilt so
that
$$
                  \sum_{a\in\mathcal H}a^{\delta-1}<\infty.        \tag{3}
$$
In the stronger case the exponent $1-\delta$ is the one in
L14430 (3). Decreasing the tilt can only shrink $\mathcal H$.

Take the earliest minimum of $2^{\sigma t}T^t x$ over the whole
future. It exists by positivity and is odd since an even site
would give a smaller value at the next step. Denote it by $a$,
at odd depth $j$. Its earlier sites satisfy
$$
             T^i x>2^{\sigma(G_j(x)-i)}a\quad(0\le i<G_j(x)).
$$
Conversely every such strict arrival at a head gives exactly
this earliest minimum.

For the upper bound allow $x<2\cdot4^n$ and use either depth
$d=n,n-1$ with $D_d(x)\ge m-1$. Estimate (2) still holds
with the doubled start cutoff since the endpoints remain below
$2^{4n}$. The starts with $j>d$ cost $O_P(n^{-P})$ in reciprocal
weight. So do those with $j\le d$ but $D_j(x)\ge m/2-1$.
Indeed put $l=\min(j,d)$ and $k=l-\lfloor m/8\rfloor$.
In either case $D_l(x)\ge m/2-1$, so $l\ge m/2-1$, and
$D_k(x)\ge m/4$ for large $n$ since a return increases the excess
by at most one. Through depth $k$ every odd site is at least
$2^{\sigma\lfloor m/8\rfloor}$ by strictness. Apply (2) with
$b=\sigma/16$ and sum over $k$.

For the remaining starts the excess after arrival must satisfy
$D_{d-j}(a)>m/2$. Since $D_r(a)\le\min(r,\tau(a))$ by the gap
two at one, we have $\tau(a)>m/2$. This restriction is on the
head alone.

## Weights of the arrivals

For strict arrivals at $a$ from odd $x$, let $K_j(h)$ sum $a/x$
at odd depth $j$ and duration $h$. Include the empty path. Put
$p_i(h)=\Pr(H_i=h)$. By
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|L14423 (6), including periodic targets]],
uniformly in $a$ we have
$$
 K_j=\sum_{i=0}^j E_i*p_{j-i},\qquad
 \sum_{i\ge0,\ h\ge u}|E_i(h)|\ll_\sigma(1+u)^{-8}\quad(u\ge0),
$$
where $E_0=K_0$, $E_i=K_i-K_{i-1}*p_1$ for $i>0$, and
convolution is in duration. As $E_i$ is supported on $h\ge i$,
$$
 \kappa_a=\sum_{i,h}E_i(h),\qquad
 \sum_h K_j(h)=\kappa_a+O_\sigma((1+j)^{-8}).
$$
If $3\mid a$ only the empty path occurs. Otherwise $\kappa_a$
is bounded below by a positive absolute constant. Indeed the
strict paths for tilt $1/128$ remain strict here, and their
row masses have a uniform positive lower limit by
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, the mass bound following (8)]].

Summing over $0\le j\le n$ therefore costs at most
$((n+1)\kappa_a+O_\sigma(1))/a$ before normalization.

By (3), heads above $B$ cost $O(n B^{-\delta})$ altogether.
This also bounds all paths with ordinary minimum above $B$,
apart from the error in (2), since the head is visited by the
deadline on all the retained paths. The remaining heads prime
to three cost at most $(n+O(1))W(B,m/2)$.

## Starts divisible by three

There is one more term in the upper bound. A head divisible by
three can only occur at the initial site. We show that starts
$x$ of this kind cost only $O(W(B,m/2))$ before normalization,
apart from the same tail and error.

For such $x$, the first gap is one. Indeed $x\ge3$ and for
$g\ge2$ we have $(10/3)2^{-(1-\sigma)g}<1$, contradicting the
head condition at the first return. Send $x$ to $v=Sx$.
This map is injective on the indicated starts and $1/x\le2/v$.
Now $v<2\cdot4^n$, $D_{n-1}(v)\ge m-1$, and the head $a$
of $v$ is prime to three. Apply the preceding cut at depth
$d=n-1$, discarding the same errors and heads above $B$.

Suppose $v$ reaches its head at odd depth $j$ and duration $h$.
The head condition at $x$ gives
$v\le 2x\le 2^{1+\sigma(h+1)}a$. On the other hand
$2^h a\ll_\sigma 3^j v$ since the earlier sites of a strict
arrival exceed $2^{\sigma r}a$ at distance $r$ from arrival.
Indeed the logarithm of the correction product is at most
$\sum_{r\ge1}2^{-\sigma r}/(3a)$. Thus
$$
 h\le\frac{\log_2 3}{1-\sigma}j+O_\sigma(1).
$$
The coefficient of $j$ is strictly below two. On durations
in this range $K_j$ has mass $O_\sigma((1+j)^{-8})$. To see
this, use the convolution above. Terms with $i>\epsilon j$
cost $O_\epsilon((1+j)^{-8})$ by $h'\ge i$ on the support
of $E_i(h')$. For the rest, choose $\epsilon$ so small that
$2(1-\epsilon)>(\log_2 3)/(1-\sigma)$. The independent sum
of $j-i$ gaps must then fall short of its mean by a fixed
fraction of $j$ for large $j$, with exponentially small
probability. Summing over $j$ costs $O(1/a)$ per head.
As $\kappa_a\gg1$ here this proves the claimed bound and
finishes the upper estimate in (1).

## Lower bound from long survival

Let $a\le B$ be a head prime to three with $\tau(a)\ge12m$.
For $r\ge12m$ put $l=\min(r,\tau(a))$. Then $D_r(a)=D_l(a)$.
All odd departures up to this point are at least three.
Multiplying the step ratios gives
$$
 D_l(a)\ge(2-\log_2(10/3))l-\log_2 a\ge2m,
$$
since $2-\log_2(10/3)>1/4$ and $a\le2^m$.
For each $0\le j\le n-12m$ retain all strict arrivals with
duration $h\le2j+m$. The resulting $x$ satisfy $D_n(x)\ge m$
and
$$
        x\le a2^h/3^j\le 2^{2m}(4/3)^n<4^n
$$
for large $n$. The earliest minimum makes these sets disjoint
over both $a$ and $j$.

The discarded duration tail in $K_j$ costs
$O_\sigma(m^{-8}+\exp(-c_1 m^2/n))$ uniformly in $j$ for
some $c_1>0$. Indeed offsets $h'>m/2$ in $E_i$ cost
$O_\sigma(m^{-8})$. At all other offsets the independent
gap sum must exceed its mean by at least $m/2$.
Thus the reciprocal contribution for this head is at least
$(n-O(m))\kappa_a/a$ before normalization. This proves (1).

## The remaining estimate

For instance take $B=n$. The starts with minimum above $n$
contribute $O(n^{1-\delta})$ before normalization. To obtain
$o(n)$ in total, it suffices along any unbounded sequence of
$n$ to make the sum of $1/a$ tend to zero over heads prime
to three through $n$ with $S^j a\ne1$
for every integer $0\le j<m/2$. Conversely if
all starts reach one, that sum tends to zero by (3).
A fixed head missing one would contribute at every sufficiently
large cutoff and would give a positive lower bound in (1).
The decay of this finite sum remains to be shown. The
[[research/models_computation/tao_power_rate/fixed_minimum|estimate at a prescribed minimum]]
describes the contribution according to its first descent.
