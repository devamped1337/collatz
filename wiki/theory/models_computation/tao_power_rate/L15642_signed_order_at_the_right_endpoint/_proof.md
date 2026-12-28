---
name: theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_proof
desc: |
  Reflect the dyadic block into the fixed point of the
  minus map. Compare the exact margin from arrivals with
  the cost of a first crossing at a prescribed site.
  Split off cycles before counting the crossing words.
tags: []
sources: []
created: 2026-12-26T23:04:21Z
updated: 2026-12-26T23:04:21Z
---

# theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_proof

***

For [[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_index|L15642]]
the exact signs use only the layer comparison
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_index|L15640]].
The larger interval uses two exponential estimates stated
below with their ranges.

## 1. Reflection and cancellation

Let $T(2v)=v$, $T(2v+1)=3v+2$, and let $J_p(x)$ count odd
departures through $p$ steps. For $p\ge1$ and $1\le x\le2^p$
put mass $+1$ for odd $x$ and $-1$ for even $x$ at
$r=T^p(x)/3^{J_p(x)}$. Denote the resulting mass at $r$
by $s_p(r)$ and its positive and negative parts by $s_p^\pm(r)$.
These are taken **after** cancellation at that point.
For $N(r)$ the reduced denominator, define
$$
 S_p(t)=\sum_{r\le t}s_p(r),\qquad
 D_p(t)=\sum_{r+1/N(r)\le t}s_p^+(r)-\sum_{r\le t}s_p^-(r).
$$

Put $z=2^p-x$ and $U(v)=-T(-v)$ on nonnegative integers,
so $U(2v)=v$, $U(2v+1)=3v+1$. With $j_i$ odd departures
of $z$ under $U$ through $i$ steps,
$$
       T^i x+U^i z=2^{p-i}3^{j_i}\quad(0\le i\le p).
$$
Indeed before date $p$ the sum is even, giving the same
next parity and proving the identity by induction. Thus
$j=j_p=J_p(x)$ and
$$
           r=1-U^p z/3^j,\qquad N(r)=3^j.                   \tag{1}
$$
After an odd departure the two sites are units modulo three
and further halvings preserve this property. This proves
reduction when $j>0$. All $r$ are in $(0,1]$ and only $z=0$
contributes at one, with mass $-1$. For $r<1$ the right
endpoint $r+1/N(r)$ is at most one. Both sums vanish at one.

Write $q_j=1-3^{-j}$ for $1\le j\le p$. An atom there requires
$U^p z=1$ by reduction. Write $A(d,j)$ as in L15640.
A first visit with $d=p-j$ even and at most $j$ odd departures
extends uniquely by odd steps at one to duration $p$.
Conversely all these starts satisfy $1\le z\le2^d<2^p$
by the inverse bound in L15640. Exactly $A(d-1,j)$ of them
are even for $d\ge1$, by removing the initial halving.
As $z$ and $x$ have the same parity, we obtain
$$
 s_p(q_p)=1,\qquad
 s_p(q_j)=A(d,j)-2A(d-1,j)\quad(1\le j<p).                 \tag{2}
$$
The second value is $-1$ at $d=1$, zero at $d=2$, and at
most $-A(d-1,j)/8<0$ for $d\ge3$ by L15640. Thus the only
positive mass displaced to one is that from $q_p$, and
$D_p(1^-)=0$.

## 2. An exact interval at every date

Write $Y=3^p(1-t)$. Since the total signed mass is zero,
compute the cumulative sums by negating the mass strictly
above the cut, with the positive part displaced for $D_p$.
For $0<Y<3^p$ set
$$
 R=\sum_{\substack{1\le l<p\\3^l<Y}}
        \big(2A(l-1,p-l)-A(l,p-l)\big).
$$
The contribution of $z=0$ and the visits to one is $R$ to
$D_p$, and $R+[Y\le1]$ to $S_p$. Indeed the root and $q_p$
cancel in the displaced sum at every such cut. In the ordinary
sum $q_p$ lies strictly above the cut just when $Y>1$.
The other arrival atoms have nonpositive mass and do not move.
They cannot coincide with any $U^p z\ge2$ by (1).

Call $z>0$ with $U^p z\ge2$ a nonarrival. It avoids one up
to and including date $p$. A nonarrival can affect either sum
only if
$$
         3^{p-j}U^p z<2Y.                                   \tag{3}
$$
Indeed even the shifted location must have
$3^{p-j}(U^p z-1)<Y$ to lie strictly above the cut.

For a nonarrival consider the product of the step factors of
$3^{i-j_i}U^i z$. An even step gives $3/2$ and an odd step
from $v\ge9$ gives at least $13/9$, both above $3^{1/3}$.
Site three can occur at most once, since it goes to $4,2,1$,
and it cannot occur together with a visit to the cycle $5,7,10$.
On this cycle each three steps have factor three. After grouping
full laps at most two factors below $3^{1/3}$ remain, each
at least $4/3$. A nonarrival starts at least at three. Thus
$$
  3^{p-j}U^p z\ge z\,3^{p/3}\left(\frac{4/3}{3^{1/3}}\right)^2
                 >2\cdot3^{p/3}.                            \tag{4}
$$
This excludes (3) when $0<Y\le3^{p/3}$ and proves the exact
formulas there. In particular $D_p(t)\ge0$ throughout
$1-3^{-2p/3}\le t\le1$.

## 3. The exponential size of the arrival margin

Suppose $\log_3 Y/p\to a\in(0,2/3)$ as $p\to\infty$.
Hereafter $\log=\log_2$, $\theta=\log 3$, $c=\theta-1$,
and $\beta=1-\theta(1-a)$. The largest integer $d$ with
$3^d<Y$ satisfies $d=ap+o(p)$, in particular $3\le d<p$
eventually. We claim
$$
                         R=2^{cap+o(p)}.                    \tag{5}
$$
Use the [[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_proof|row counts in L15547, Section 4]].
Among odd starts first reaching one under $U$ with $l$ even
departures, the full count is $2^{cl+o(l)}$. Its lower bound
already uses at most $\lfloor l/2\rfloor$ odd departures.
Indeed that construction takes exactly this many in the
transferred words, and an earlier visit to the fixed point
removes only odd steps. Summing the upper bound over possible
initial halvings gives $A(l,\infty)\le2^{cl+o(l)}$ for all
starts. This bounds $R$ above as required. For the lower bound
use only the term at $d$, which is at least $A(d-1,p-d)/8$
by (2). Since $p-d\ge\lfloor(d-1)/2\rfloor$ eventually, the
odd starts just described prove (5).

We show that the nonarrival contributions to each sum are
$O(2^{(ca-\delta)p})$ for some $\delta>0$ along the given
sequence. For $0<a<1/2$, (3) and (4) give $O(Y3^{-p/3})$
possible starts. This suffices since
$\theta(a-1/3)<ca$ for $a<1/2<\theta/3$.
Assume henceforth $1/2\le a<2/3$.

## 4. First crossings

Put
$$
      M=(2/3)^p Y=2^{\beta p+o(p)},\qquad
      V_i(z)=2^i3^{-j_i}U^i z .
$$
Starting at $z$, this value stays fixed at an even step
and decreases by $2^i3^{-j_i-1}$ at an odd step. In the
ordinary sum computed from above, a nonarrival contributes
$(-1)^z$ when $V_p(z)<M$ and zero otherwise. Displacement
subtracts at most one per start from the contributing positive
masses that cross the cut, possible only when
$$
           V_p(z)-2^p3^{-j_p}<M\le V_p(z).
$$
These alternatives use the signed row after cancellation.

For $1\le z<M$ the ordinary alternating sum over all starts
is bounded by one. To restrict to nonarrivals pay for the
number of omitted visits to one there. For $z\ge M$ with
$V_p(z)<M$ use the first crossing at step $i+1$. With
$j=j_i$ the site $y=U^i z$ must satisfy
$$
                M3^j2^{-i}\le y<M3^j2^{-i}+1/3 .
$$
The displacement case satisfies the same test at $i=p$
with width one. In each case $i,j$ prescribe at most one
integer $y$, and $y\ge2$. Since $y\le2(y-1)$ this gives
$$
             i-\theta j+\log y\le\beta p+o(p).              \tag{6}
$$
For the omitted visits from $z<M$ use the first arrival
date $i$, its odd count $j$, and $y=1$. They satisfy (6)
as well since $2^i3^{-j}=V_i(z)\le z$. There are only
polynomially many triples to count.

## 5. Counting at the prescribed sites

Use the first line of
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|L15430, proof (7)]]
at an arbitrary ternary address. For inverse words of $T$
of length $n$, let $k_r$ be the odd count on the first $r$
inverse steps and $A_*=\max_{0\le r\le n}(\theta k_r-r)$.
For fixed $0<u\le1/2$ the admitted words at any one address
satisfy
$$
 \sum (3u)^{k_n}(1-u)^{n-k_n}2^{-\alpha(u) A_*}\le2^{o(n)},
 \qquad \alpha(u)=\max(0,\log(3u)/c).                       \tag{7}
$$
The error is uniform in the address. Negating a path for
$U$ gives a path for $T$, so use the integer address $-y$.
A word and endpoint determine the start. For lengths up to
$p$ we may use $o(p)$ uniformly, allowing the trivial count
for bounded lengths.

At $u=1/3$ we have $\alpha=0$. Thus at a fixed triple $(i,j,y)$
the count is at most $2^{c(i-j)+o(p)}$. If
$j\ge(1-a+\eta)p$ for a small fixed $\eta>0$, this saves
$c\eta p$ in the exponent against (5).

For $j<(1-a+\eta)p$, take $h=i$ when there is no repeated
site through $i$. Otherwise take $h$ to be the first entry
to the cycle containing $y$. Given $h,i,y$ the cycle part
is unique, since the map restricted to any cycle is bijective.
Thus $v=U^h z$ and the initial odd count $k=j_h$ are fixed
as well. The sites before $h$ are distinct. Any odd departure
in the cycle part is from a site at least five. Indeed we use
only first visits to one or nonarrivals, and three cannot lie
on a cycle. Consequently
$$
 h-\theta k+\log v
   \le \beta p+\log(15/14)(j-k)+o(p).                       \tag{8}
$$
To see this, multiply $2^h3^{-k}v$ by the product of
$1-1/(3w)$ at odd departures $w$ from $h$ to $i-1$ to get
$2^i3^{-j}y$, and use (6).

For each inverse prefix of the initial segment of length $h$,
$2^{r-\theta k_r}$ is the corresponding earlier site divided
by $v$, times the product of $1-1/(3w)$ over the odd departures
on that segment. Their reciprocals sum to $O(\log(p+2))$
by distinctness. Hence $A_*\le\log v+O(\log(p+2))$ at $-v$.

For $0<s\le1$ put $u=1-2^{-s}$ and
$\chi(s)=(s-1)\theta-\log(2^s-1)$. This function decreases
to zero since $2^s/(2^s-1)\ge2>\theta$. The negative log of
the weight before the factor involving $A_*$ is
$s(h-\theta k)+\chi(s)k$, and $\log(3u)=sc-\chi(s)$ gives
$\alpha(u)\le s$. By (7) at $-v$ and (8), the log count
for this choice of $h$ is at most
$$
          s\beta p+s\log(15/14)(j-k)+\chi(s)k+o(p).         \tag{9}
$$

## 6. The gap in the exponent

Set $a_0=\max(a,3/5)$ and $s=-\log a_0$. Then
$\chi(s)>s\log(15/14)$. Indeed at $s_*=\log(5/3)$,
$\chi(s_*)=s_*\theta-1>1/10$ by $s_*>7/10$ and
$\theta>19/12$, while $\log(15/14)<1/10$ by
$15^{10}<2\cdot14^{10}$. Use $s\le s_*$ and monotonicity.

Thus (9) is at most $p(s\beta+\chi(s)(1-a+\eta))+o(p)$.
At $\eta=0$ and $a\ge3/5$ its coefficient is
$H_2(a)-\theta(1-a)$, with $H_2$ binary entropy in bits.
This strictly concave function has tangent $ca$ at $2/3$.
It lies strictly below $ca$ here. For $a\le3/5$ the coefficient
is the tangent at $3/5$ with slope one, so it stays strictly
below $ca$ to the left too. Choose $\eta>0$ small enough to
preserve the gap. Summing the polynomial number of possibilities
for $i,j,y,h$ proves the required saving.

For the given sequence $Y>1$ eventually. Both $D_p$ and $S_p$
therefore equal $R$ up to an exponentially smaller error, and
each is $(3/2)^{ap+o(p)}$. For fixed $\epsilon>0$ any sequence
of failures of $D_p(t)\ge0$ in
$1-3^{-(1/3+\epsilon)p}\le t\le1$ at unbounded dates would
lie outside the exact range of Section 2. A subsequence would
have $\log_3 Y/p\to a\in[1/3,2/3-\epsilon]$, contradicting
the positive asymptotic. This proves the claimed uniform sign.
