---
name: research/models_computation/tao_power_rate/paradoxical_peak
title: The peak at one paradoxical time and odd count
desc: |
  In a shrinking interval of positive deficits the largest
  first visit count at one odd target, time and odd count
  detects escape. Its normalized upper limit is an integral
  maximum over escaping components.
tags: []
sources: []
created: 2026-12-24T09:08:24Z
updated: 2026-12-24T09:08:24Z
---

# The peak at one paradoxical time and odd count

***

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers, and let
$S$ send an odd site to the next odd site. Write $J_t(x)$
for the number of odd sites among $T^i x$ for $0\le i<t$.
Put $L=\log_2 X$ for real $X>2$ and set
$$
 \alpha=\log_2 3,\qquad \gamma=1-\alpha/2,\qquad
 c=\gamma\ln 2,\qquad \phi(s)=e^{-s^2/2}/\sqrt{2\pi}.
$$

For odd $y>0$ and integers $t\ge1$, $0\le j\le t$, let
$N_X(y,t,j)$ count odd $x\in[X,2X]$ with $x<y$ first visiting
$y$ at time $t$ with $J_t(x)=j$. Take $C(X)$ to be the largest
such count subject to
$$
             t\le X^{.98},\qquad 0<d=t-\alpha j<L^{-1/9},       \tag{1}
$$
with maximum zero on an empty set. This is a finite test at
each $X$ since one need only follow the given starts to the
deadline. In the
[[research/models_computation/tao_power_rate/paradoxical_octaves|octave count]]
many durations can contribute. Here one pair suffices. We get
$$
 \text{every orbit is bounded}
 \quad\Longleftrightarrow\quad
 \liminf_{X\to\infty}\frac{\sqrt L}{X} C(X)=0 .                 \tag{2}
$$
In the bounded case the full limit is zero. We derive the
upper limit in general and the shape of the counts along
each escaping orbit.

## Correction measures

Two starts belong to the same component if their paths meet,
possibly at different dates. An unbounded orbit has distinct
sites and tends to infinity. Call its component escaping.
Write
$$
 D_t(x)=\frac{x3^{J_t(x)}}{2^t T^t x}
       =\prod_{\substack{0\le i<t\\T^ix\ {\rm odd}}}
                       \frac{3T^ix}{3T^ix+1}.
$$
The [[research/models_computation/tao_power_rate/optimal_segments|simple path count and reciprocal sum]]
bound the number of distinct sites of a simple path through
height $V$ by $O(V^{.97})$. Summing reciprocals by octaves
gives $D_t(x)\ge D_*>0$ with an absolute constant whenever
the sites through time $t$ are distinct. This holds up to
any first visit. In particular all nonempty counts in (1)
have $X<y\le 2X/D_*$ since $x=2^d y D_t(x)$.
On escape put $Q(x)=\lim_t D_t(x)\in[D_*,1)$.

For an escaping component $E$ use the finite measure
$$
 \mu_E=\lim_{V\to\infty}\frac1V
                 \sum_{\substack{x\le V\\x\in E}}\delta_{Q(x)}
$$
in the weak sense, where $\delta_u$ denotes a unit mass
at $u$. To see existence, fix an odd $z\in E$ prime to three
and let $a$ run along $z,Sz,\ldots$. Write $P(a)$ for the
starts visiting $a$, $H_a(x)$ for their first visit time,
and $\mu_a$ for the limiting measure defined as above on
$P(a)$ with product $D_{H_a(x)}(x)$. By
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|the first visit law of L14158]]
this is an atomless singular measure of positive mass.
Let $\rho_a$ be its image by $u\mapsto Q(a)u$.
This is the law with normalization $1/V$ for $Q(x)$ on
$P(a)$ since the product factors there. The visitor sets
increase, so the measures $\rho_a$ increase, by testing
against nonnegative continuous functions.

The union of the visitor sets is $E$. To control the mass
outside one such set, fix $M$ and choose $a$ far enough
along the orbit that every member of $E$ through $M$ visits
$a$. Any $x\in E$ missing $a$ avoids every site through $M$.
The least value on its orbit is therefore above $M$. It is
at most the site at the first minimum of $2^{i/128}T^ix$ over $i\ge0$.
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|tightness of the tilted minimum in L13778]]
the upper density of these starts tends to zero as $M$ grows.
This proves the weak limit and $\rho_a\uparrow\mu_E$ in
total variation. Hence $\mu_E$ has mass the natural density
of $E$, is atomless and is carried on a countable union of
null sets.

Under the finite-place rational Subspace Theorem one also
gets mutual singularity of $\mu_E$ and its image under every
fixed dilation by $r>0$, $r\ne1$. Indeed
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174 (1) gives this for each first visit measure]],
hence also for $\rho_a$. For each $a$ choose a set of full
$\rho_a$ mass null for its dilate. The points in all but
finitely many of these sets have full $\mu_E$ mass, since every
later set has full mass for each fixed earlier measure.
These points form a null set for the dilate of $\mu_E$ by
the same monotonicity. The peak formula below uses only atomlessness.

## A uniform estimate on one orbit

Put
$$
 I_E(\lambda)=
    \int_{1\le\lambda u\le2}\lambda u\,d\mu_E(u)
                    \qquad(\lambda\ge1).
$$
This is continuous by atomlessness and vanishes for
$\lambda>2/D_*$. For $y=S^kz$ with $X<y\le 2X/D_*$ we have
$$
 \frac{\sqrt L}{X}N_X(y,t,j)
 =c\sqrt\gamma\,
  \phi\left(\frac{2\gamma(j-k)-L}{\sqrt{L/\gamma}}\right)
  I_E(y/X)+o(1).                                                \tag{3}
$$
The error is uniform in $k,t,j$ for this fixed $z$ subject to
the positive deficit window in (1), even without the deadline.

First apply [[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (3) for the exact minimum]]
to a singleton $\{y\}$. For arbitrary odd $y>X$ the reciprocal
mass of all first visitors at $(t,j)$ whose minimum through
entry exceeds $M$, multiplied by $\sqrt L$, is
$$
                         O(M^{-\eta})+o(1)                     \tag{4}
$$
for some $\eta>0$, uniformly in $y,t,j$ in the deficit window.
Indeed the scale $\log_2 y+d$ is at least $L$. Sum the errors
over minima and use $\phi\le\phi(0)$ with the tail bound on
their limiting masses. For the normalized count in (3) this
costs at most twice (4).

Fix $M$ and $a=S^m z$ as above. For large $X$ we have $k>m$.
Any first visitor to $y$ passing through a site at most $M$
has passed through $a$ by entry, since that small site visits
$a$ and $a$ visits $y$ on a path without repetitions. Thus
we may count all paths through $a$ at the cost (4).

Let $g$ be the time from $a$ to $y$ and $B=D_g(a)$. The
prefix to $a$ needs time $h=t-g$ and odd count $r=j-k+m$.
With $\lambda=y/X$ its deficit is
$$
 w=h-\alpha r=d+\log_2(yB/a)=L+O_a(1).
$$
The cutoff on $x$ and conversion from reciprocal weights to
counts use the test
$$
 F(u)=2^d\lambda B u\,
       [1\le 2^d\lambda B u\le2]\,[2^d B u<1],
$$
where brackets denote indicators. Indeed $u=D_h(x)$ gives
$x/X=2^d\lambda B u$. These tests have bounded supremum and
total variation uniformly on $[0,1]$.

Let $R_F(h,r)$ sum $F(D_h(x))/x$ over all first visitors
to $a$ at $(h,r)$, with impossible rows zero. The
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof|bounded variation estimate in L14158, The size cutoff at one date]]
gives uniformly
$$
 \sqrt w\, R_F(h,r)=
 2c\sqrt\gamma\,\phi\left(\frac{2r-h}{\sqrt{w/\gamma}}\right)
                  \int F\,d\mu_a+o(1).
$$
For $r<0$ the Gaussian also tends uniformly to zero since
$2r-h=2\gamma r-w$. For $r\ge0$ we have $h\ge r$ for large
$X$. As $a$ is odd, the odd part of the row is exactly
$R_F(h,r)-R_F(h-1,r)/2$ by removing the initial halving
of each even start. This leaves the same product and the
same test. The second row uses deficit $w-1$. Both Gaussian
arguments have numerator $2\gamma(j-k)-L+O_a(1)$ and
denominator $\sqrt{L/\gamma}(1+O_a(1/L))$. The replacements
in (3) cost $o(1)$ uniformly, by continuity on bounded
arguments and decay outside them. The odd restriction thus
leaves the factor $c\sqrt\gamma$.

As $X$ grows, $k$ tends to infinity, so $B\to Q(a)$ and
$d\to0$. In the integral, $F$ can be replaced by
$\lambda Q(a)u[1\le\lambda Q(a)u\le2]$ with error $o(1)$
uniformly in $\lambda$. Indeed $Q(a)<1$ and the atomless
measure $\mu_a$ gives uniformly vanishing mass to intervals
of vanishing length. This gives the integral defining
$I_E(\lambda)$ with $\rho_a$ in place of $\mu_E$. Its error
is at most twice the missing mass. Let $M$ grow in (4)
and take $a$ sufficiently far along the orbit for each $M$.
This proves (3).

## Attaining the peak

Choose $j$ within $o(\sqrt L)$ of $k+L/(2\gamma)$ with
$t=\lceil\alpha j\rceil$ satisfying the deficit window.
Indeed the first convergent denominator $q\ge6L^{1/9}$ of
$\alpha$ is $O(L^{4.12/9})=o(\sqrt L)$ by the
[[research/models_computation/tao_power_rate/tail_minimum_deficit|denominator bound and rotation estimate (4) for a full block]].
Among $q$ consecutive integers starting at the rounded center
at least $qL^{-1/9}-3$ have $\{-\alpha j\}$ in the required
open interval. Thus the maximum in (3) over the pair,
without the deadline, is
$$
                  c\sqrt\gamma\,\phi(0)I_E(y/X)+o(1).           \tag{5}
$$
This also holds with the deadline whenever $k=O(X^{.97})$,
since then the chosen $t$ is $O(X^{.97}+L)$.

In particular choose $u_0\in(0,1)$ in the support of $\mu_E$.
For every large $X$ take the first odd site $y$ on the orbit
from $z$ at least $6X/(5u_0)$. Since $Sv\le(3v+1)/2$,
$$
              6/5\le (y/X)u_0\le 9/5+O(1/X).
$$
A fixed neighborhood of $u_0$ therefore contributes positive
mass to $I_E(y/X)$ uniformly. All preceding odd sites are
distinct and $O_{u_0}(X)$, so the simple path count gives
$k=O_{u_0}(X^{.97})$. Equation (5) gives a positive lower
limit in (2) on escape.

Conversely, if every orbit is bounded then for fixed $M$
no start through $M$ reaches any $y>X$ once $X$ is large.
All counted visitors therefore satisfy (4). Letting $M$
grow proves (2).

## The upper limit

More precisely, with empty supremum zero,
$$
 \limsup_{X\to\infty}\frac{\sqrt L}{X}C(X)
 =c\sqrt\gamma\,\phi(0)
        \sup_{E\ {\rm escaping},\ \lambda\ge1} I_E(\lambda).   \tag{6}
$$
For the lower bound fix $E,\lambda$ with positive integral.
Then $\lambda>1$ by atomlessness. Take successive odd record
highs $y$ on the orbit from $z$ and $X=y/\lambda$. Again
$k=O_\lambda(X^{.97})$, so (5) applies. For the upper bound
a positive upper limit forces, by (4), some fixed site at most
$M$ visiting the maximizing targets along a subsequence.
These targets grow, so the fixed site escapes. Its odd orbit
after the first odd return lies in the odd sites prime to three
and contains all sufficiently late targets on that subsequence.
Apply (3) there and bound the Gaussian by its maximum.

The unresolved estimate is $C(X)=o(X/\sqrt L)$ along some
unbounded sequence. Singularity of the correction law allows
positive mass on the fixed interval in (3). Shrinking the
deficit as in (1) still allows the central Gaussian value.
A proof of the estimate needs to exclude that contribution.
The criterion concerns escape only and allows additional cycles.
