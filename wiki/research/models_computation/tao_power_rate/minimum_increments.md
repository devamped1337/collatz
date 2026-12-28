---
name: research/models_computation/tao_power_rate/minimum_increments
title: Increments of fast return weights by minimum
desc: |
  At consecutive depths the signed weights grouped by minimum
  converge in absolute sum to a nonnegative measure. A minimum
  surviving to the later depth gives a positive increment at
  that depth under an exponential size bound. Two threshold
  scales distinguish escape from cycles.
tags: []
sources: []
created: 2026-12-24T06:35:21Z
updated: 2026-12-27T05:30:29Z
---

# Increments of fast return weights by minimum

***

The [[research/models_computation/tao_power_rate/fixed_minimum|weight at a fixed minimum]]
can grow linearly when that minimum never descends. We recover
the coefficient by subtracting two rows without dividing by
depth. The difference can have either sign at a given endpoint.
Summing over endpoints gives a nonnegative limit at each minimum.

## The finite rows

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers and write
$S$ for the next odd site. For odd $x$ put
$$
 G_k(x)=\sum_{i=0}^{k-1}v_2(3S^ix+1),\qquad
 D_k(x)=2k-G_k(x),\qquad m_k(x)=\min_{0\le i\le k}S^ix .
$$
As in the [[research/models_computation/tao_power_rate/consecutive_depths|comparison at consecutive depths]],
use $m=\lceil n^{2/3}\rceil$ at both $k=n,n+1$. For odd
$z,y>1$ put
$$
 A_{k,m}(z,y)=
 \sum_{\substack{0<x<4^k,\ x\ {\rm odd}\\D_k(x)\ge m\\
                  m_k(x)=z,\ S^kx=y}}\frac1x,\qquad
 R_n=A_{n+1,m}-A_{n,m},\qquad P_n(z)=\sum_y R_n(z,y).
$$

Fix a small tilt $\sigma>0$ and $0<\delta<1$ as in the
[[research/models_computation/tao_power_rate/finite_survival|finite survival bounds (1) and (3)]].
All sums over $a$ below run over the odd heads, those $a$ with
$2^{\sigma t}T^ta\ge a$ for every integer $t\ge0$.
Use the strict arrival weights $\kappa_a$ there, bounded above
and bounded away from zero on heads prime to three, and zero on
multiples of three. We have $\sum_a a^{\delta-1}<\infty$.
Write
$$
 m_*(a)=\min_{r\ge0}S^ra,\qquad
 w_z=\sum_{a:m_*(a)=z}\frac{\kappa_a}a .
$$
Then
$$
                     \sum_{z>1}|P_n(z)-w_z|\to0 .                \tag{1}
$$
Here $w_z>0$ exactly when $3\nmid z$ and $m_*(z)=z$.
Indeed $S$ takes values prime to three. Conversely any such
$z$ is itself a head since each intervening even site is at
least the next odd one. Thus $w_z\gg1/z$ in this case.

For $r\ge0$ write $V_a(r)$ for unit mass at $(m_r(a),S^ra)$
if $m_r(a)>1$, and zero otherwise. Set $V_a(r)=0$ for $r<0$.
Let $v_a$ be its projection onto the minimum. Put
$$
 U_n(B)=\sum_{a\le B}\frac{\kappa_a}a V_a(n+1),\qquad
 u_n(B)=\sum_{a\le B}\frac{\kappa_a}a v_a(n+1).
$$
For integers $1\le H\le N$ and $B\ge2$, with both sums over
$N\le n<N+H$, we have
$$
 \begin{aligned}
 \left\|\frac1H\sum_n (R_n-U_n(B))\right\|_1
     &\ll N^{-1/3}+H^{-1}+B^{-\delta},\\
 \frac1H\sum_n\|P_n-u_n(B)\|_1
     &\ll N^{-1/3}+H^{-\delta}+B^{-\delta}.
 \end{aligned}                                                   \tag{2}
$$
The second bound takes absolute values before averaging.
The total weight of either positive approximation is the sum
of $\kappa_a/a$ over heads through $B$ avoiding one through
return $n+1$.

## Retaining the minimum and the endpoint

Cut at the earliest minimum of $2^{\sigma t}T^tx$ over all
$t\ge0$. Its site $a$ is a head. If this arrival has odd depth
$j$ and duration $h$, then
$T^ix>2^{\sigma(h-i)}a$ for $0\le i<h$. Conversely any such
strict arrival at a head gives exactly this cut. At depth
$k\ge j$ the retained pair therefore contributes $V_a(k-j)$.

Let $K_{a,j}(h)$ sum $a/x$ over these strict arrivals from odd
starts, including the empty arrival. Write $p_j$ for the law
of $H_j$, the sum of $j$ independent gaps with probabilities
$2^{-g}$ at $g\ge1$. Use the
[[research/models_computation/tao_power_rate/finite_survival|strict arrival convolution and its uniform duration tail]]
$$
 K_{a,j}=\sum_{i=0}^j E_{a,i}*p_{j-i},\qquad
 \sum_{i,h\ge0:\ h\ge u}|E_{a,i}(h)|\ll(1+u)^{-8}.
$$
Here $E_{a,i}$ is supported on $h\ge i$. Write
$e_{a,i}=\sum_h E_{a,i}(h)$ and
$b_{a,j}=\sum_h K_{a,j}(h)=\sum_{i=0}^j e_{a,i}$.
Thus $b_{a,j}\ll1$, $b_{a,j}\to\kappa_a$ and
$|e_{a,i}|\ll(1+i)^{-8}$ uniformly in $a$.

We claim
$$
 \left\|R_n-\sum_a\sum_{i\ge0}\frac{e_{a,i}}a V_a(n+1-i)\right\|_1
                         \ll n^{-1/3}.                           \tag{3}
$$
The [[research/models_computation/tao_power_rate/finite_survival|high path estimate (2) and the cut following it]]
discard $j>k$ at cost $O_P(n^{-P})$ for every $P>0$.
Indeed strictness keeps the path above $2^{\sigma\lfloor m/8\rfloor}$
through return $k-\lfloor m/8\rfloor$, where the excess is
at least $m-\lfloor m/8\rfloor$. For $k=n+1$ the same estimate
applies with $\lceil k^{2/3}\rceil\le m+1$ and a smaller fixed
height exponent. The heads $a>2^m$ with $j\le k$ cost
$O(n2^{-m\delta})$ by the bound on $b_{a,j}$. For the others
the duration restriction gives
$x\le a2^h/3^j\le4^k$, with equality impossible for odd $x$.

For each remaining $a$ and $r=k-j$ the coefficient of
$V_a(r)/a$ in the row is
$$
             \sum_{h:\ 2j-h\ge m-D_r(a)}K_{a,j}(h).              \tag{4}
$$
If $V_a(r)\ne0$, all odd departures before $r$ are at least
three. Multiplying the step ratios gives
$$
 D_r(a)\ge (2-\log_2(10/3))r+\log_2(S^ra/a)
             \ge (2-\log_2(10/3))r-m .
$$
For $r\ge Cm$ with $C$ sufficiently large we may therefore
replace (4) by $b_{a,j}$ at cost
$O(m^{-8}+\exp(-c m^2/n))$ per coefficient. Indeed offsets
$h'>m/2$ in $E_{a,i}$ cost $O(m^{-8})$. Otherwise the discarded
gap sum exceeds its mean by at least $m/2$, and exponential
Markov with parameter a small multiple of $m/n$ gives the bound.

For $r<Cm$ compare (4) at $j=n-r$ and $j+1$. At each offset
$(i,h')$ the centered gap sum has the same threshold
$m-D_r(a)-2i+h'$ in both expressions. Terms with $i>n/4$
cost $O(n^{-8})$. For $i\le n/4$ the laws of
$2(j-i)-H_{j-i}$ and $2(j+1-i)-H_{j+1-i}$ differ in absolute
sum by $O(1/n)$ by
[[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_proof|the centered gap estimate (9)]].
Thus the difference costs $O(1/n)$, and replacing it by
$b_{a,j+1}-b_{a,j}=e_{a,j+1}$ costs the same.

The extra term $r=n+1$ contributes $b_{a,0}=e_{a,0}$ after
the large $r$ replacement. Summing the errors over $r$ and
against $1/a$ costs $O(m/n)$ in absolute sum. Restoring the
omitted heads in the series costs $O(2^{-m\delta})$, proving (3).

## Projection and block estimates

For each fixed $a,i$, the projection $v_a(n+1-i)$ stabilizes
at unit mass at $m_*(a)$ if this exceeds one, and at zero
otherwise. Absolute summability in (3) gives (1).

In (3) restrict to $a\le B$ at cost $O(B^{-\delta})$.
Replacing $V_a(n+1-i)$ by $V_a(n+1)$ after summing over a block
costs at most $2i$ per unweighted term, since the two intervals
of indices differ only at their ends. Summing against
$|e_{a,i}|/a$ and dividing by $H$ gives the first bound in (2).
For the second, $v_a$ changes at most $a+1$ times, including
its initial appearance. Hence
$$
 \sum_{n=N}^{N+H-1}\|v_a(n+1-i)-v_a(n+1)\|_1
       \le 2\min(H,i(a+1))\ll H^{1-\delta}(ia)^\delta .
$$
The bound on $e_{a,i}$ and $\sum_a a^{\delta-1}<\infty$ give
the second estimate.

## Threshold counts at each minimum

For $t\ge0$ put
$$
 K_{n,z}(t)=\sum_y
       \big([A_{n+1,m}(z,y)>t]-[A_{n,m}(z,y)>t]\big).
$$
Call $z$ escaping if $S^rz\to\infty$. Otherwise its orbit
enters a cycle with $k_z$ odd sites.
For each fixed $R>0$,
$$
 \sum_z\int_0^R
 \left|K_{n,z}(t)-[z\text{ escaping}][t<w_z]\right|\,dt\to0 .    \tag{5}
$$
For every bounded continuous $f$ on $[0,\infty)$,
$$
 \sum_z\left|\int_0^\infty f(t/n)K_{n,z}(t)\,dt-w_z f(s_z)\right|
 \to0,\qquad
 s_z=\begin{cases}
 0 & z\text{ escaping},\\
 w_z/k_z & \text{otherwise}.
 \end{cases}                                                     \tag{6}
$$

An individual difference of indicators has integral of its
absolute value equal to $|R_n(z,y)|$. By (3) we may choose
finitely many pairs $(a,i)$ so that outside their moving sites
the total cost is at most $\epsilon+o(1)$. For large $n$ each
retained nonzero term has $z=m_*(a)>1$. Let $l_a$ be the first
odd depth attaining $m_*(a)$. For escaping $z$ the selected
endpoints are $S^{n-q}z$ with $q=i+l_a-1\ge-1$. For other
$z$ they are cycle sites. We may enlarge the selection to
whole cycles and to all $-1\le q\le Q$ at each selected escaping
minimum, for any sufficiently large fixed $Q$.

Fix an escaping $z$ and an integer $q\ge-1$. At $y=S^{n-q}z$
we have
$$
 A_{n,m}(z,y)\to c_{z,q}
   =\sum_{\substack{a:m_*(a)=z\\l_a\le q}}
              \frac{b_{a,q-l_a}}a,\qquad
 A_{n+1,m}(z,y)\to c_{z,q+1}.
$$
Indeed after the cut, a path of minimum $z$ must visit $z$.
The subsequent orbit is injective and stays above or at $z$
if $m_*(z)=z$. If $m_*(z)<z$, such a path is impossible for
large $n$ since the length after visiting $z$ must be $n-q$.
In the former case the visit occurs at depth $j+l_a$, forcing
$j=q-l_a$ or $q+1-l_a$, respectively. For each fixed head the
duration restriction then loses vanishing weight by (4) and
the large $r$ bound. The bound $b_{a,j}\ll1$ gives domination
after division by $a$, and cuts after the deadline cost $o(1)$.

We have $c_{z,-1}=0$ and $c_{z,Q+1}\to w_z$ as $Q\to\infty$
by dominated convergence. Thus the limiting indicator
differences for $-1\le q\le Q$ telescope in $L^1(0,\infty)$
to $[t<c_{z,Q+1}]$. This proves the escaping contribution to
(5) and (6) on the selected rows by letting $Q$ grow.

At each cycle site $y$ of a selected nonescaping $z$ we have
$A_{k,m}(z,y)/n\to w_z/k_z$ for both depths. For a fixed head
with $m_*(a)=z$, all sufficiently large $r$ have minimum $z$
and reach $y$ in one residue class modulo $k_z$. Discarding
$r<Cm$ costs $O(m/a)$ before division. The large $r$ estimate
then reduces the claim for this head to averaging
$b_{a,k-r}\to\kappa_a$ along that residue class as $k-r$ grows.
For any other head only finitely many $r$ have minimum $z$.
The normalized contribution is bounded by $O(1/a)$, giving
the assertion by summation.

If $w_z>0$, both heights at these cycle sites leave every
bounded interval. If $w_z=0$, all heads with $m_*(a)=z$ must
be divisible by three. Such heads can have signed increments
even though their limiting weight is zero. We treat this case
separately below. For (6) in either case, continuity permits
replacing $f(t/n)$ by $f(s_z)$ on each selected interval at
cost $o(1)$ since (3) bounds the sum of interval lengths.
The signed integrals then sum to $P_n(z)$ up to the omitted
variation. By (1) this gives (6), since the total $w_z$ outside
the selected rows is at most $\epsilon$ by (1) and (3).

For (5), a selected $z$ has $m_*(z)=z$, so $w_z=0$ requires
$3\mid z$. The only start with this minimum is $x=z$ itself,
since no odd return lands at a multiple of three. Its excess
at depth $k$ is at least $(2-\log_2(10/3))k$ by the product
bound. Thus for both depths the row has one entry $1/z$ for
large $n$, giving $K_{n,z}=0$ even if the endpoint changes.
This finishes (5) by letting $\epsilon$ tend to zero.

## A shorter cutoff and a sharper block bound

Take instead $m=\lceil\sqrt n\ln n\rceil$ at both depths, for
$n\ge3$. Equations (1), (5) and (6) still hold. In (2) and (3)
the errors $N^{-1/3}$ and $n^{-1/3}$ become $(\ln N)/\sqrt N$
and $(\ln n)/\sqrt n$ respectively. Indeed the proof of the high
path estimate uses $O_b(nm^{-d})$ for every fixed $d>0$ and
$O(n^2\exp(-c m^2/n))$ with a fixed $c>0$.
Both still decay faster than every inverse power. The large $r$
tail costs $O(nm^{-8}+n\exp(-c' m^2/n))$ and the short range
costs $O(m/n)$ as before. The remaining arguments need only
$m\to\infty$, $m=o(n)$ and these errors tending to zero.

There is a further improvement to the second bound in (2).
If each simple shortcut path has $O(X^\xi)$ sites through $X$
with $\delta<\xi<1$, the projection $v_a$ changes at most
$O(a^\xi)$ times. Indeed its strict decreases occur at distinct
sites below $a$ before any repetition. Replace $i(a+1)$ above
by $O(ia^\xi)$ and interpolate with exponent $\delta/\xi$.
This gives $H^{-\delta/\xi}$ in place of $H^{-\delta}$ with
the same summability condition on the heads. One may use
$\xi=0.97$ by the
[[research/models_computation/tao_power_rate/optimal_segments|simple path count]],
or $\xi=0.906311$ with the inputs of L14098.

## First visits and a positive increment at one depth

For odd $z>1$ prime to three put $L_z=\min\{i\ge1:S^iz<z\}$,
with empty minimum infinity. For integers $d\ge0$ write
$$
 F_d(z)=\sum_{\substack{x>0\ {\rm odd},\ S^dx=z\\
                         S^ix>z\ (0\le i<d)}}\frac1x.
$$
Give $F$ value zero at negative indices, including $-\infty$.
These first visits have no duration or size cutoff.

There are absolute $c_0,\epsilon>0$ such that for all large $n$,
using the same integer $m$ at both depths, uniformly for
$$
     \sqrt n\ln n\le m\le\epsilon n,\qquad z\le 2^{c_0m},
$$
we have
$$
 P_n(z)=F_{n+1}(z)-F_{n+1-L_z}(z)
                +O\left(\frac mn F_{n+1}(z)\right).              \tag{7}
$$
In particular if $S^jz\ge z$ through $j=n+1$, then
$$
                      P_n(z)\gg F_{n+1}(z)\gg 1/z.               \tag{8}
$$
One can take $m=\lfloor\epsilon n\rfloor$ and test minima up
to an exponential function of the depth. Only this section uses
a linear cutoff. No survival beyond the two rows is assumed.

### Cut only through the first visit

Fix one admissible tilt $\sigma\le1/128$. Use the
[[research/models_computation/tao_power_rate/fixed_minimum|cut through the first visit in (3) and (4)]]
with $\sigma$ in place of $1/16$. Take odd $a$ with $S^la=z$
and $S^ia>z$ for $0\le i<l$, allowing $l=l(a)=0$ at $a=z$.
Keep those $a$ for which $2^{\sigma t}T^ta\ge a$ through
that visit. These starts form a subset of $Z_z$
there, so for some absolute $\eta>0$,
$$
                    \sum_{a\ge R}1/a\ll R^{-\eta}.
$$
In this section sums over $a$ use just these starts. Cutting
at the earliest tilted minimum through the first visit gives
a strict arrival at $a$, followed by $l$ returns to $z$. The
strict arrival visits only sites above $a$ before the cut,
so conversely every such concatenation gives a first visit.
The
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|strict arrival estimates in L14423 (6)]]
used in (4) hold for any odd target, independently of its future.
Thus the same definitions of $b_{a,j}$ and $e_{a,j}$ apply even
when $a$ is not a global head. With $b_{a,j}=0$ for $j<0$,
$$
                    F_d(z)=\sum_a\frac{b_{a,d-l}}a .
$$

In fact $b_{a,j}\gg1$ for units at every $j\ge0$. For large
$j$ this follows by uniform convergence to $\kappa_a$. For
bounded $j$, at a unit $u$ choose $g$ in $\{3,4,5,6\}$ so that
$(2^g u-1)/3$ is an odd unit. Of the two choices integral by
parity of $g$, at most one has $2^g u\equiv1\bmod 9$. The
predecessor exceeds $2^{\sigma g}u$ and the intervening sites
are successive doubles going backwards. Iterating gives a
strict arrival of weight at least $(3/64)^j$ in $b_{a,j}$.
In particular $F_d(z)\gg1/z$ for $d\ge0$ by $a=z$.

### Compare the two depths before summing over cuts

In either row, with $r$ returns after the cut, the minimum
equals $z$ exactly when $l\le r<l+L_z$. There is no error for
cuts after the deadline. Apply (4) separately to each retained
$a\le2^m$ with $l\le n+1$. After removing the factor $1/a$,
the main term in the difference is
$$
        \sum_{l\le r\le n+1,\ r<l+L_z} e_{a,n+1-r}
                  = b_{a,n+1-l}-b_{a,n+1-l-L_z},
$$
again taking the second term as zero for $L_z=\infty$.

The error for a unit is $O(m/n)$ uniformly. Indeed take
$\epsilon$ small enough that $Cm\le n/2$ for the constant
in the large $r$ estimate. Its total error is
$O(nm^{-8}+n\exp(-c m^2/n))$. For $r<Cm$ the centered gap
comparison costs $O(1/n)$ per term as before. For $3\mid a$
only the empty arrival exists. Its contribution is exact,
since both large depths clear the duration threshold whenever
the row contains this start, by the lower bound on $D_r(a)$.

For $a>2^m$ the two rows and the omitted parts of the two
first visit sums together cost $O(n2^{-m\eta})$. For the
other cuts the lower bound on $b_{a,n+1-l}$ for units makes
the total error $O((m/n)F_{n+1}(z))$. Choose $0<c_0<\eta$.
Then $n2^{-m\eta}=o((m/n)/z)$ uniformly, proving (7).
Decrease $\epsilon$ once more to obtain (8). For sublinear
$m$ in this range the error is $o(F_{n+1}(z))$.

## Bounds for the first visit comparison

Use $m=\lceil\sqrt n\ln n\rceil$ and let $F_d^*(z)$ restrict
$F_d(z)$ to starts below $4^d$. For each fixed odd $z>1$ prime
to three, the
[[research/models_computation/tao_power_rate/increment_errors|truncation estimate (11) and dyadic bound (1)]]
give
$$
 \lim_{n\to\infty}\frac{P_n(z)}{F_{n+1}^*(z)}
       =[L_z=\infty].
$$
Indeed $F_d(z)$ tends to a positive limit by the summable
cut decomposition above, convergence of $b_{a,j}$ and the
term $a=z$. When $L_z<\infty$ the two terms in (7) therefore
cancel in the limit. Otherwise the subtraction is zero.
Truncation changes the denominator by $o(1)$ and in the
latter case we even have
$$
 \frac1N\sum_{N\le n<2N}
       \left|1-\frac{P_n(z)}{F_{n+1}^*(z)}\right|\ll_z N^{-1/2}.
$$
On finite descent $\sum_n |P_n(z)|<\infty$. It suffices to
prove a liminf strictly below one for the ratio at each fixed
$z$, since every orbit missing one has a permanent minimum
prime to three after its first odd return. By (1), it also
suffices to prove $\liminf_n P_n(z)\le0$ for each such $z$.
The
[[research/models_computation/tao_power_rate/minimum_pairs|count of neighboring starts with different minima]]
expresses the same question after only five times the binary
logarithm of the sampling height in shortcut steps.

There are also restrictions on how the positive contributions
can occur. The
[[research/models_computation/tao_power_rate/minimum_groups|sum over surviving minima]]
bounds the combined weight of first visits at different depths.
On a cycle, even first visits with
[[research/models_computation/tao_power_rate/minimum_cycle_mass|an arbitrarily small logarithmic correction]]
have a uniform lower bound proportional to the cutoff through
the available part of a lap. Escape forces both
[[research/models_computation/tao_power_rate/minimum_rank|a large triangular matrix of endpoints]]
at one depth and
[[research/models_computation/tao_power_rate/paradoxical_octaves|a positive proportion of paradoxical starts]]
sharing an endpoint in every sufficiently large octave. None
of these bounds forces the required strict inequality.
