---
name: theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/_proof
desc: |
  Use occupation to force a bounded visit at fixed excess
  height. Count laps separately on cycles. One digit-change
  estimate bounds all small odd counts simultaneously.
tags: []
sources: []
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/_index|the statement]].
Only the elementary occupation estimate of L14150 is
needed until the digit argument. Put $\theta=\log_2 3$.

## Distinct sites

At each odd departure from $z$ the expression defining $Q$
gains a factor $1+1/(3z)$, and even departures preserve it.
Thus the limit exists and
$$
 \frac{Q(x)}x=\prod_{\substack{h\ge0\\T^h x\text{ odd}}}
                      \left(1+\frac1{3T^h x}\right)>1 .       \tag{6}
$$
Some odd departure occurs since successive halvings of a
positive integer must reach an odd site. Every repeated
site forces eventual periodicity and infinitely many repeats
of an odd departure, so $Q$ is infinite in that case.
Otherwise the sites are distinct and escape.

On any segment of distinct sites the number through height
$Z\ge1$ is at most $10 Z^{1-\delta}$ for the absolute
$\delta>0$ in L14150. Consequently for $Y\ge1$, on any
such segment, finite or infinite,
$$
 \sum_{z>Y}\frac1z
 \le\sum_{l\ge0}\frac{10(2^{l+1}Y)^{1-\delta}}{2^lY}
 \ll Y^{-\delta}.                                             \tag{7}
$$
For an infinite path take increasing finite prefixes.
Including the site one if present gives an absolute bound
on the full reciprocal sum. Hence the correction product
on any distinct segment is bounded above absolutely, since
$\ln(1+1/(3z))\le1/(3z)$. In particular $Q$ is finite on
escape, and there
$$
 \min_{h\ge0}T^h x>Y\quad\Longrightarrow\quad
                   \ln(Q(x)/x)\ll Y^{-\delta}.
$$
If a site at most $Y$ occurs, its odd part occurs too and
$Q(x)/x\ge1+1/(3Y)$. For the bounded target in the statement
choose $Y_\epsilon$ large enough that the upper bound above
is strictly less than $\ln(1+\epsilon)$.

## Heights and agreement

For every $t\ge0$ the definition gives
$$
 Q(T^t x)=2^{-t}3^{J_t(x)}Q(x).                               \tag{8}
$$
If the set in (2) is nonempty then $A>n$ by (6). Every
member escapes and has the same ratio $Q(x_j)/x_j=A/n$.
Hence each path visits some $y\le Y_{A/n-1}$. At that
visit (8) reads
$$
                 Q(y)/A=2^{-t}3^{j+J_t(x_j)}.
$$
For each fixed $y$ this determines the two integer exponents
uniquely by prime factorization. In particular $j$ is bounded
above by the exponent of three. There are only finitely
many choices of $y$. This proves (2).

Equality in (1) persists at later dates by determinism,
so the relation is an equivalence by taking the later of
two dates for transitivity. On escape (8) gives equality
of normalized heights for related indices. Conversely if
the heights agree after normalization and both paths belong
to one escaping component, choose a common site even if
the two dates differ. The last display with their common
$A$ forces the same date and adjusted count. Every escaping
class is therefore finite.

For the level in (3) choose a reference start $x_*$ in
the component and set $i(x_*)=0$. If $T^t x=T^s x_*$ put
$i(x)=J_s(x_*)-J_t(x)$. Further common steps leave the
difference unchanged. Any two choices are ordered along
the common tail since there is no repetition. This gives
the required increment, and any other normalization adds
a constant. Sites on the reference path have unbounded
levels because odd departures recur indefinitely. Once
$I$ exceeds the levels of the finitely many sites of this
component through $Y_\epsilon$, no start with $i(x)\ge I$
can visit those sites. This proves (3).

## Periodic classes

Fix a class in a periodic basin, and choose $y$ on its
cycle of period $P$ and odd count $R_0$. Write
$\rho=R_0/P$. The product around a lap gives
$2^P>3^{R_0}$, so $1-\theta\rho>0$. Let $t$ be the first
visit to $y$ from $x_j$ and $r=J_t(x_j)$. The value
$$
                         j+r-\rho t
$$
is unchanged if a later visit to $y$ is used, since the
extra steps are whole laps. For related indices take a
common visit at or after agreement. The adjusted counts
and dates then coincide, so this value is constant on
the class.

Before the first visit all departure sites are distinct.
A repetition would trap the path on a cycle before it
could reach $y$ for the first time. Hence
$2^t y=3^{j+r}n$ times a product between one and an
absolute constant by (7). Taking logarithms yields
$$
 t=\theta(j+r)+O_{n,y}(1),\qquad
 j+r-\rho t=(1-\theta\rho)(j+r)+O_{n,y}(1).
$$
The fixed value therefore bounds $j$. This proves
finiteness also in the periodic case.

## One multiplier for all odd counts

Assume (H) of L15422. Let $D_H(x)$ count changes between
adjacent digits in the lowest $H$ places of the binary
expansion, padding above by zeros if necessary. Since two
and three are multiplicatively independent, L15425 (5)
with $a=1,b=2,k=1,q_1=3,M=H$ gives
$$
 \sum_{l=0}^{H-1}\frac1{1+D_H(3^l x)}\ll E(H)^{O(1)}
$$
uniformly for positive odd $x$. No trailing zeros are
removed in this application.

For $r=J_H(x_j)\le R$ let $0=t_1<\cdots<t_r<H$
be the odd dates. The first is zero because $n$ is odd.
Iterating the affine rule and multiplying by $3^{R-r}$ gives
$$
 3^{R-r}2^H T^H x_j=3^{j+R}n+M_j,\qquad
 M_j=\sum_{i=1}^r 2^{t_i}3^{R-i}.
$$
The sum $M_j$ is odd. Its binary digit sum is at most
$\sum_{i=1}^r(1+\theta(R-i))\ll R^2$, by the bit lengths
of the powers of three and subadditivity under addition.
Truncating to $H$ places cannot increase the digit sum.
Each one accounts for at most two changes. Negation modulo
$2^H$ leaves the lowest bit of an odd integer set and
complements all higher bits in these places, changing
the transition count by at most one. Thus
$D_H(3^{j+R}n)\ll R^2$.

Apply the reciprocal sum once with $x=3^{\min\mathcal I+R}n$.
Every counted index contributes $\gg R^{-2}$, proving (4)
without a separate estimate for each $r$.

## Visits from large exponents

It suffices to prove (5) for $0<\eta<1/2$, since reducing
$\eta$ strengthens the conclusion. For every visit to the
bounded target,
$$
 t_j\ge\theta j-\log_2 Y_\epsilon
$$
because $T^t x_j\ge2^{-t}3^j n$. Put
$m=\lfloor H^{1-\eta/2}\rfloor$. Discard $j\le m$ and
partition the remaining interval into consecutive blocks
of length $m$, discarding a final incomplete block. This
costs $O(m+1)=o(H)$ indices. At every remaining visit
$t_j\ge m$ for large $H$, since $\theta>1$. On each full
block use (4) with horizon $m$ and
$R=\lceil H^{1/2-\eta}\rceil$. The exceptional fraction
is at most
$$
       O(R^2 E(m)^{O(1)}/m)=H^{-3\eta/2+o(1)}.
$$
All other visits have $J_{t_j}(x_j)\ge J_m(x_j)>R$.
This proves (5). In a fixed escaping component the levels
at the bounded target have a fixed upper bound whenever
a visit exists. Subtracting the number of odd departures
gives the stated upper bound on the initial level.
