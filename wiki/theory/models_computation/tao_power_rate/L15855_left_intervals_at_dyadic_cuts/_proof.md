---
name: theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/_proof
desc: |
  Reflect a longer block and retain its last few steps.
  Their offsets change the arrival margin by a bounded
  factor in its argument. The remaining new crossings
  involve at most eight sites at each odd count.
tags: []
sources: []
created: 2026-12-27T02:22:18Z
updated: 2026-12-27T02:22:18Z
---

# theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/_proof

***

For [[theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/_index|L15855]]
we transfer the estimates of
[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_proof|L15642]]
using the final-step bounds of
[[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/_proof|L15854, proof (6)]].
A separate interval uses only the finite inputs to the
reflected layer comparison.

## 1. Reflection about the dyadic cut

Take $b/L$ in lowest terms in
$\{1/8,1/4,3/8,1/2,3/4\}$ with $L=2^h$.
Write $p=n+h$, $n\ge1$, $t=(b-\delta)/L$ with
$0\le\delta<1/3$, and $Y=3^n\delta$.
For $T(2v)=v$, $T(2v+1)=3v+2$ let $J_p(x)$ count
odd departures. Give $r=T^p x/3^{J_p(x)}$ weight one
for odd $x$ and minus one for even $x$, $1\le x\le2^p$.
Write $S_p(t)$ for the sum through $t$ and $D_p(t)$
for the sum after moving each positive net mass right
by the reciprocal of its reduced denominator.

Since $r\ge x/2^p$, discard $x>b2^n$. The retained
block has total signed mass zero. Compute either sum by
negating the mass strictly above the cutoff. Put
$$
 z=b2^n-x,\qquad U(v)=-T(-v),\qquad y=U^n z,
 \qquad k=J_n(-z).
$$
The two starting arguments $x,-z$ differ by $b2^n$,
so they have identical first $n$ parities and
$A=T^n x=b3^k-y$ by induction. Set
$$
 J=J_h(A),\qquad d_h(A)=L3^{-J}T^h(A)-A,\qquad
 W=L3^{-J}.
$$
The ordinary rejection and the possible rejection after
moving a positive mass are respectively
$$
      y-d_h(A)<\delta3^k,\qquad
      y-d_h(A)-W<\delta3^k .                                  \tag{1}
$$
Indeed $r=(A+d_h(A))/(L3^k)$ has reduced denominator
$3^{k+J}$ by the unit property after an odd step.
The negated mass of one rejected start is $(-1)^z$.

Group by $(k,y)$ before applying the last $h$ steps.
All starts in one group have the same final location
and width. Let $\widetilde D$ result from moving each
group's positive net mass separately. Cancellation across
groups can only decrease the positive mass lost in the
shift. Hence
$$
                     \widetilde D\le D_p(t)\le S_p(t).        \tag{2}
$$
Discarded starts cannot influence cancellation at or
below the cut, since they already lie strictly above it.

## 2. The contribution of arrivals

At $z=0$ the site $A=b$ is odd, so $d_h(A)>0$.
This start supplies one even at $\delta=0$. The all-odd
start $z=1$ costs at most one in each sum. Together
these two contribute between zero and one. Consider
the other visits to one, so $y=1$ and $k<n$.
For $k=0$ a visit requires $z=2^n$, hence $b=3$.
Here $A=2$, $h=2$ or $3$, and $d_h(A)=2/3$. There is
no rejection or displacement.

For $1\le k<n$ put $l=n-k$. Let $A(l,k)$ count starts
first reaching one under $U$ with $l$ even and at most
$k$ odd departures, including time zero. As in L15642,
proof (2), the group has signed mass $-M_l$, where
$$
 M_l=2A(l-1,n-l)-A(l,n-l)\ge0,\qquad
 M_l\ge A(l-1,n-l)/8\quad(l\ge3).
$$
Indeed each such visit pads with odd steps at one and
all starts satisfy $z\le2^l<b2^n$, so the group is complete.
The group does not move in $\widetilde D$. By L15854,
proof (6), $0\le d_h(b3^k-1)\le2/3$ since the residue
of $b3^k$ has one of the five allowed forms. Thus in
both $S_p(t)$ and $\widetilde D$ this group contributes
$M_l$ exactly when
$$
                   (1-d_h(b3^k-1))3^l<Y .
$$
Writing $R_n(v)=\sum_{1\le l<n,\ 3^l<v}M_l$, the total
from these groups lies between $R_n(Y)$ and $R_n(3Y)$.

## 3. Bounds using only finite inputs

For $y\ge2$ and $k>0$, $y$ is a unit. At $y\le8$ use
L15854, proof (6), and at $y\ge9$ use $d_h(A)+W\le L$
from the same proof. This gives
$$
             y-d_h(A)-W\ge y/24 .
$$
At $k=0$, $y\ge2$ forces $b=3,y=2,A=1$.
Then $d_h(1)\le7/9$ by direct iteration, and all starts
are even so no shift is needed. In particular either sum
in (2) at its two extremes receives contributions from
nonarrivals only at
$$
                       3^{n-k}y<24Y .                         \tag{3}
$$

The step estimate of L15642, proof (4), for a nonarrival
is $3^{n-k}y\gg z3^{n/3}$ and $3^{n-k}y>2\cdot3^{n/3}$.
It applies here without a size restriction on $z$.
Indeed $z\ge3$. Only the odd sites three, five, and seven
can have step factor below $3^{1/3}$ for the product
$3^{i-J_i(-z)}U^i z$. Site three occurs at most once,
and on the cycle containing five and seven each three
steps give factor three. At most two exceptional factors
remain, each at least $4/3$. This proves both bounds.

There are thus $O(Y3^{-n/3})$ candidates in (3), none
for $12Y\le3^{n/3}$. The latter gives the all-date sign.
In the remaining range $3^{n/3}/12<Y\le3^{12n/25}$ let
$d$ be largest with $3^d<Y$. For large $n$ we have
$3\le d<n$ and
$$
 R_n(Y)\ge \tfrac18 A(d-1,n-d)
            \ge \tfrac18\,437223^{\lfloor(d-1)/38\rfloor}.    \tag{4}
$$
Use the block $(38,23)$ in
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_proof|L15640, proof (4)]].
Take the fewer than 38 remaining doublings first.
They preserve the live residues $0,1$ of $w=2u-1$
modulo three since $w\mapsto1+2w$. Every complete block
has at least $437223$ continuations ending at residue
one, and $23\lfloor(d-1)/38\rfloor\le n-d$.

Put $\gamma=(\log_3 437223)/38<1$. The right side of (4)
is $\gg Y^\gamma$, so its ratio to $Y3^{-n/3}$ grows
at least as fast as a fixed positive multiple of
$3^{n(1/3-(12/25)(1-\gamma))}$. The exponent is positive
by $437223^{36}>3^{418}$. This gives $D_p(t)\ge0$
uniformly for $\delta\le3^{-13n/25}$ and large $n$
using only the finite estimates.

## 4. The larger interval and the common rate

Suppose $\log_3 Y/n\to a\in(0,2/3)$. By L15642, proof (5),
$$
               R_n(Y),\ R_n(3Y)=(3/2)^{an+o(n)}              \tag{5}
$$
where each quantity has the indicated rate. The crude
nonarrival cost in Section 3 is exponentially smaller
when $a<1/2$ since $a\log_3 2<1/3$.
For $1/2\le a<2/3$ use the first-crossing estimate
in L15642, proof Sections 4–6. We detail why it applies
to the longer block and altered cutoff.

Write $\theta=\log_2 3$, $\beta=1-\theta(1-a)$, and
$$
     M=2^n\delta=2^{\beta n+o(n)},\qquad
     V_i(z)=2^i3^{-J_i(-z)}U^i z .
$$
Every nonarrival with $V_n(z)<M$ is rejected by (1).
The full interval $1\le z<M$ lies in the retained block.
Its alternating sum costs at most one before omitting
the arrivals. At the first arrival of an omitted start,
say at date $i$ with odd count $j$ and site $v=1$,
$2^i3^{-j}v\le z<M$. For $z\ge M$ with $V_n(z)<M$
take the first crossing at $i+1$. The drop is
$2^i3^{-j-1}$ at an odd step with $j$ prior odd steps.
Thus the prescribed site $v=U^i z$ satisfies
$$
           M3^j2^{-i}\le v<M3^j2^{-i}+1/3 .
$$
Here $v\ge2$, so $v\le2M3^j2^{-i}$.

All further possible nonarrival contributions, including
the extra displacement loss, have $i=n,j=k,v=y$ with
$$
         \delta3^k\le y<\delta3^k+L,\qquad y<24\delta3^k
$$
by (1), (3), and $d_h(A)+W\le L$. Thus each $i,j$
has at most eight extra sites. All triples satisfy
$$
              i-\theta j+\log_2 v\le\beta n+o(n).             \tag{6}
$$
The change by $\log_2 24$ is absorbed here.

For clarity, the bound proved in L15642, Sections 5–6,
counts all paths to a prescribed triple satisfying (6)
that are first arrivals or have avoided one. Its inverse
estimate is at the address $-v$ and imposes no upper
bound $2^n$ on the start. For $j\ge(1-a+\eta)n$ it
bounds the binary log count by
$(\theta-1)(i-j)+o(n)$. Below this range it removes any
cycle suffix and bounds the binary log count, for each
possible entry date, by
$$
  n\big(s\beta+\chi(s)(1-a+\eta)\big)+o(n),\qquad
  s=-\log_2\max(a,3/5),\quad
  \chi(s)=(s-1)\theta-\log_2(2^s-1).
$$
These are precisely the two estimates there with the
same site condition (6). Their strict gap below
$(\theta-1)an$ for sufficiently small fixed $\eta>0$
depends on $a$ alone. Summing polynomially many choices
preserves an exponential saving over (5). Thus both
extremes in (2) have the rate in (5), proving the claim
for the ordinary and shifted sums.

For fixed $\epsilon>0$ an unbounded sequence of failures
in $0\le\delta\le3^{-(1/3+\epsilon)n}$ would have to
satisfy $12Y>3^{n/3}$. A subsequence would then have
$\log_3 Y/n\to a\in[1/3,2/3-\epsilon]$, contradicting
the positive asymptotic. The five possible centers are
finite, so the onset can be taken uniform over them.
