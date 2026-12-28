---
name: theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/active_windows
desc: |
  Compare the active dates produced by different odd counts
  after a wait. Refining interval covers gives a power lower
  bound in probability. An area bound for disjoint triangles
  improves the power for the mean.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/active_windows

***

This proves the elementary bounds of
[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_index|L15407]]. We use the active dates and
excursion estimate of [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, Sections 1–2]].
Logarithms are binary except for $\ln$. Put
$$
 \theta=\log 3,\quad b_0=2-\theta,\quad K_0=21/4,\quad
 \delta=\frac1{2\log K_0},\quad p=\frac1{2(1-\delta)},\qquad
 \alpha_*=\frac{1/2-b_0+pb_0}2 .
$$
For a pair starting tied write $N_I$ for the number of departures
from count zero in an interval $I$, $N_*$ for their total, and
$A$ for the set of active dates. At translation $q$,
$L(q)=\mathbb E N_*$. Given the history at a departure the duration
$\sigma$ through the next return, including the departure step,
has tail $O(n^{-1/2})$ at $n\ge1$. Thus
$$
 \mathbb E\min(\sigma,n)\ll\sqrt n,\quad
 \mathbb E\sqrt{\min(\sigma,n)}\ll\log(2+n),\quad
 \mathbb E\#(A\cap[0,n))\ll\sqrt n\,\mathbb E N_{[0,n)} .
 \tag{1}
$$
The last bound sums the first conditionally at departures.
We always trim excursion covers to the observation horizon
before using these moment bounds.

## 1. Comparing two exponents

Take $W$ large and $q$ odd. Compare each of $v+q3^B$ and
$v+q3^{B+d}$ with the same fresh Haar $v$, where $B,d$ are
nonnegative integers. Prime the second comparison. Let $P_r(A,I)$
be the least cost of covering $A\cap I$ by intervals, charging
an interval of diameter $D$ the cost
$$
 c_r(D)=\sqrt{\max(1,(4D/r-1)/3)} .
$$
Trim the intervals to covered dates. The empty set has zero
cost. Fix $0<\epsilon<1/10$, put $K=K_0(1+\epsilon)$, and take
$$
 r\ge(\ln W)^2,\quad
 (13/4+\epsilon)r\le\theta d\le(13/4+3\epsilon/2)r,\quad
 g=\lceil(13/4+2\epsilon)r\rceil.
$$
Enlarge a closed interval $I$ by $10^5r$ at each end, clipping
on the left at zero, to get $I^+\subset[0,W]$. Write
$$
 X=P_r(A,I^+),\quad Y=P_r(A',I^+),\quad
 x=P_{Kr}(A,I),\quad y=P_{Kr}(A',I).
$$
We claim, outside probability $O(W^{-4})$,
$$
 X+Y\ge x+y+\max(x,y).
 \tag{2}
$$
In particular, with $\phi(z)=\log(2z)$ at $z\ge1$ and
$\phi(0)=0$,
$$
 \phi(X)+\phi(Y)\ge\phi(x)+\phi(y)+
   \tfrac12(\mathbf1_{x>0}+\mathbf1_{y>0}).
 \tag{3}
$$
Indeed $X\ge x,Y\ge y$. For positive $x,y$, (2) gives
$(X-x)/x+(Y-y)/y\ge1$ and $XY\ge2xy$. If only $x$ is
positive, either $Y\ge1$ or $X\ge2x$.

Use the numerator $P_t(z)$ and offset $U_t(z)=2^{-t}P_t(z)$
of (1) in L15406 for the prefix of $z$. From the one-step
recursion,
$$
 \mathbb E\sqrt{U_{t+1}}\le
 \kappa\,\mathbb E\sqrt{U_t}+1,\qquad
 \kappa=(1+\sqrt3)/(2\sqrt2)<1 .
$$
Hence with the stated probability all offsets of the three rows
through $W$ are at most $W^{10}$. Put
$\Delta_t=P_t(v+q3^B)-P_t(v)$ and use $\Delta'_t$ at $B+d$.
If neither comparison is active on $[t,t+g)$, equal counts at
$t$ and common words of length $g$ give
$$
 3^{J_t(v)+B}q+\Delta_t=
 3^{J_t(v)+B+d}q+\Delta'_t=0\bmod 2^{t+g}.
$$
Then $\Delta'_t-3^d\Delta_t$ is an integer divisible by
$2^{t+g}$ and bounded in magnitude by
$2^t(1+3^d)W^{10}<2^{t+g}$. Thus
$$
 \Delta'_t=3^d\Delta_t .
 \tag{4}
$$
This persists through the common gap.

Take optimal fine covers of the two rows. Group intervals by
joining those at distance at most $g$ and taking connected
components. For a group spanning $[a,b]$ call it complete when
$[b+1,b+1+g]\subset I^+$ and either $[a-g,a]\subset I^+$ or
$\inf I^+=0$. Then (4) holds at $a$ by the preceding gap, or
from zero before any activity. It holds at $b+1$ by the following
gap. All counts agree at each endpoint. Put
$$
 Z=\Delta_{b+1}-3^{J_{b+1}(v)-J_a(v)}\Delta_a
$$
and define $Z'$ likewise. Then $Z'=3^d Z$. If the first move
of the group in a comparison occurs at $i$, then $v_2(Z)=i$
for that comparison. In fact the contributions before $a$ have
been removed, those from $a$ up to $i$ exclusive cancel because
the total counts on the group agree, and just one row contributes
an odd multiple of $2^i$ at $i$. If there is no move then $Z=0$.
One comparison moves at $a$ since this is an active date and the
counts start tied. Therefore both move there and
$$
 3^d2^a\le|Z'|\le2^{b+1}W^{10}.
$$
For the upper bound each local contribution is a nonnegative
part of its whole numerator. In particular $b-a\ge13r/4$ for
large $W$.

## 2. The cost within one group

Consider a group meeting $I$. Write $u\ge v$ for its two fine
costs after relabeling and $F=u+v$. We give coarse covers of
costs $U,V$ with
$$
 U+V+\max(U,V)\le F .
 \tag{5}
$$
Summing proves (2), since the sum of the maxima dominates the
maximum of the sums.

Measure diameters in units $(1+\epsilon)r$. Put
$$
 D=\frac{b-a}{(1+\epsilon)r},\quad
 f(z)=\frac{3z^2+1}4,\quad
 C(D)=\sqrt{\max(1,(4D/K_0-1)/3)} .
$$
An interval of fine cost $z$ has diameter at most $f(z)$ in
these units. Gaps within a group are at most $13/4$ for large
$W$. Use the lesser of each family's fine cost and the cost of
one coarse interval over its span. These bounds apply since
coarsening never raises costs.

For a complete group both families start at $a$ and $u,v\ge1$.
One reaches $b$ and costs at least two, either from two intervals
or from a single interval of original diameter at least $13r/4$.
Thus $F\ge3$. Set
$$
 Q(z)=\max(f(z),17z/4-13/4).
$$
For $j$ intervals with fine costs $z_i\ge1$ totaling $z$, convexity
first in the allocation of the excess over one, then in $j$, gives
$$
 \sum_i f(z_i)+13(j-1)/4
 \le f(z-j+1)+17(j-1)/4\le Q(z).
$$
Order the intervals by left endpoint with one from each row at
$a$ first. Their joint span is bounded by the larger diameter
bound, saving at least one from the sum. Each subsequent
interval extends the span by at most its diameter plus $13/4$.
Consequently
$$
 D\le Q(u)+Q(v)-1.
 \tag{6}
$$

If $F\ge7$, use $Q(z)\le3z^2/4+2.8$ by completing the square,
and $Q(z)=f(z)$ for $z\ge14/3$.

* For $u\ge14/3$ and $v\le u/2$, (6) gives
  $D\le15u^2/16+2.05\le K_0 f(u/2)$. Thus $U\le u/2$ and
  $V\le v\le u/2$.
* For $u\ge14/3$ and $v\ge u/2$, use $u^2+v^2\le5F^2/9$
  to get $D\le5F^2/12+2.05\le K_0 f(F/3)$ and $U,V\le F/3$.
* For $u<14/3$ both linear branches apply, giving
  $D\le17F/4-7.5\le K_0 f(F/3)$ for $F\ge7$.

Each case gives (5). For $3\le F\le7$ let $j$ be the total
number of intervals. If $j=2$, coarse costs are bounded by
$\max(1,u/\sqrt{K_0})$ and $\max(1,v/\sqrt{K_0})$. Twice the
first plus the second is at most $F$, since either both are one
or $2u/\sqrt{K_0}\le u$.

For $3\le j\le7$ set $D_j=f(F-j+1)+17(j-2)/4$. Concentrate
the excess on one interval as above to obtain $D\le D_j$.
One family lies within the first $j-1$ intervals, whose span
is at most $D_j-17/4$ by the same bound. It suffices that
$$
 2C(D_j)+C(D_j-17/4)\le F\qquad (j\le F\le7).
 \tag{7}
$$
For $j\ge4$ each cost on the left is convex in $F$, being
the maximum of one and a multiple of
$\sqrt{(F-j+1)^2+c}$ with $c\ge0$. For $j=3$ replace the
second cost by its upper bound $\max(1,(F-2)/\sqrt{K_0})$ to
get convexity. In all cases check only $F=j,7$. If $a,b$ are
the respective squared costs after that replacement, the two
rational tests are $F^2-4a-b\ge0$ and
$(F^2-4a-b)^2\ge16ab$. Substitution gives both at all ten
endpoints, also checked in the
[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/evidence/_index|finite evidence]].
This proves (7).

For an incomplete group meeting $I$, the enlargement at each
unprotected end forces $D>10^4$. Allowing a gap after every
interval except the last gives $D\le Q(u)+Q(v)+13/4$ if both
families occur, or $D\le Q(u)$ with $v=0$ otherwise. Hence
$D\le3(u^2+v^2)/4+10$ and $u>50$. If $v\le u/2$, use
$D\le15u^2/16+10\le K_0 f(u/2)$, giving $U\le u/2,V\le v$.
Otherwise $D\le5F^2/12+10\le K_0 f(F/3)$, giving $U,V\le F/3$.
This finishes (5).

## 3. Disjoint triangles in a rectangle

We need an area estimate to locate many intervals with activity.
In the rectangle $[0,H]\times[0,R]$ consider finitely many
disjoint triangles
$$
 x\ge a_i,\quad t\le T_i,\quad t-x\ge c_i,\qquad
 L_i=T_i-a_i-c_i\ge m>0,
$$
with $a_i\in[0,H]$, $a_i+c_i\ge0$, and $T_i\le R$. A triangle
may cross the right edge. For $0<m\le R$ and $H\ge C R$ with
a large absolute $C$, the uncovered area $D$ satisfies
$$
 D\gg H R^{1-b_0}m^{b_0}.
 \tag{8}
$$

For $e\ge0$ replace triangle $i$ by the set where all three
of $x-a_i,T_i-t,t-x-c_i+e$ lie in $[0,L_i]$. The replacements
are disjoint up to boundaries. At a point common to two of them
the sum of the three coordinatewise minima is
$\min(T_i,T_j)-\max(a_i,a_j)-\max(c_i,c_j)+e\le e$
by original disjointness. Two minima come from the same triple.
Their sum is at least $e$ because the triple sums to its side
plus $e$ and the third coordinate is at most its side. Equality
forces a boundary.

At $x=a_i+u$ for $0\le u\le L_i$ the replacement has vertical
section of length $(L_i-|e-u|)_+$. Its area is $A_i f(e/L_i)$,
where $A_i=L_i^2/2$ and here
$$
 f(z)=
 \begin{cases}
 1+2z-2z^2&0\le z\le1,\\
 (2-z)^2&1\le z\le2,\\
 0&z\ge2 .
 \end{cases}
$$
Write $G(e)=\sum_i A_i(f(e/L_i)-1)$. Disjointness inside the
rectangle yields
$$
 G(e)\le D+O(eR(1+\ln(2R/e)))\qquad (0<e\le2R).
 \tag{9}
$$
Indeed on crossing the right edge a triangle gains at most
$e L_i$ outside the rectangle by the section formula, and a
gain requires $L_i\ge e/2$. The crossing triangles with
$l\le L_i<2l$ lie in $[H-2l,H+2l]\times[0,R]$, each of area at
least $l^2/2$. Their sides therefore sum to $O(R)$ per dyadic
scale.

For $0<e\le m/2$ we have
$(e/2)\sum_i L_i\le G(e)\le e\sum_i L_i$. Bound $\sum_i L_i$
by (9) at $m/2$, then use (9) itself above $m/2$. Integration
gives
$$
 \int_0^{2R}G(e)e^{-1-b_0}\,de\ll Dm^{-b_0}+R^{2-b_0}.
$$
Here $e$ is the variable of integration. The logarithmic factor
near zero is integrable since $0<b_0<1$. Integrating the displayed
polynomials by parts gives
$$
 \int_0^\infty(f(z)-1)z^{-1-b_0}\,dz
  =\frac{6-2^{3-b_0}}{b_0(1-b_0)(2-b_0)}=0 .
$$
Thus the preceding integral through $2R$ equals
$(2R)^{-b_0}\sum_i A_i/b_0$ since $G(e)=-\sum_i A_i$ beyond
$2R$. Now $\sum_i A_i\ge HR-D$. Taking $C$ large absorbs the
term $O(R^{2-b_0})$, proving (8).

For a positive odd integer $q_0$, take integers $R\ge m\ge2$,
$\theta b_1\ge2R$, and $B_0\ge C R$. Among integer pairs
$b_1\le b<b_1+B_0,\ 1\le s\le R$, at least
$$
 \gg B_0 R^{1-b_0}m^{b_0}
 \quad\text{satisfy}\quad
 \|q_0 3^b/2^s\|_{\mathbb R/\mathbb Z}>2^{-4m}.
 \tag{10}
$$
Associate a cell $\theta(b-b_1)\le x<\theta(b-b_1+1)$,
$s-1<t\le s$ to each pair. At a failure let $n$ be the nearest
integer and $r=n2^s3^{-b}$. Then $n>0$ and $r\ne q_0$ by
parity. For each distinct $r$ so obtained use a triangle with
$$
 b_r=\max(b_1,-v_3(r)),\quad a_r=\theta(b_r-b_1),\quad
 T_r=\min(R,v_2(r)),\quad c_r=\theta b_1+2m+\log|q_0-r| .
$$
Since $3^{b_r}(q_0-r)$ is an odd integer, $a_r+c_r\ge2m$.
At $x=\theta(b-b_1),t=s$ one has $s-x\ge c_r+2m$, so the
side is at least $2m$ and the triangle contains the whole
cell since $2m>1+\theta$. If two triangles intersect, take
$b=\max(b_r,b_{r'})$ and $s=\min(T_r,T_{r'})$. The upper left
corner of the intersection would put $q_0 3^b/2^s$ within
$2^{-2m}$ of the two distinct integers $r3^b/2^s,r'3^b/2^s$.
Thus the triangles are disjoint. Apply (8) with $H=\theta B_0$.
Every uncovered point belongs, up to boundaries, to a cell of
(10), proving the bound.

## 4. The mean after a wait

Now take $B\sim\mathrm{Bin}(W,1/2)$ independently of $v$ with
integer $W$ large, and use the odd shift $q3^B$. Put
$R=\lfloor c\sqrt W\rfloor$ for sufficiently small absolute
$c>0$, $m=\lfloor R^p\rfloor$, and $M=C_0m$ with a large fixed
integer $C_0$. For $1\le s\le R$ put
$I_s=[\max(0,s-M),s]$. We claim
$$
 J=\sum_{s=1}^R\Pr(A\cap I_s\ne\varnothing)
 \gg R^{1-b_0}m^{b_0}.
 \tag{11}
$$
Lift $q$ to a positive odd integer $q_0$ equal to it modulo
$2^{R+1}$. This preserves activity through $R$. In (10) take
$b_1=\lceil W/2\rceil,\ B_0=\lfloor\sqrt W\rfloor$. For every
indicated $b,s$ and $0\le j\le s$, Stirling's formula gives
$\Pr(B=b-j)\gg1/B_0$. Thus the expected number satisfying the
test with $b=B+J_s(v)$ has the lower bound in (11), by independence.

When $s\ge M$ and $I_s$ has no activity the counts at $s$
coincide and the preceding $M$ parities agree. Thus the distance
in (10) is at most the absolute difference of the two offsets
at $s$, by integrality of the lifted shift. This difference
is that at $s-M$ times
$3^{J_s(v)-J_{s-M}(v)}2^{-M}$. Its square root restricted to
this event has mean at most $O(\kappa^M)$ given $B$. Bound the
earlier magnitude by the sum of the offsets and drop the event.
The final $M$ fresh parities of $v$ are independent of the
earlier offsets. Thus the chance to pass (10) without activity
is $O(2^{2m}\kappa^M)\ll\exp(-m)$ for large $C_0$. When $s<M$
there is activity at zero. This proves (11).

Write $N=\mathbb E N_{[0,2R)}$ for the randomized shift. We show
$$
 N\ge R^{2\alpha_*-o(1)}.
 \tag{12}
$$
Otherwise take $\zeta>0$ and an unbounded sequence with
$N\le R^{2\alpha_*-\zeta}$. The identities
$$
 2\alpha_*+1/2=1-b_0+pb_0,\qquad
 2\alpha_*=1-b_0+pb_0-p+p\delta
$$
give $N\sqrt R\log^2 R=o(J)$. Fix $\epsilon$ as in Section 1,
and refine through scales
$r_i=m(\ln W)^{-3}K^{-i}$, $0\le i\le l$, stopping at the last
$r_l\ge(\ln W)^2$. Then $l=\ln m/\ln K+O(\ln\ln W)$.
Starting at $I_{s,0}=I_s$, enlarge at both ends by $10^5r_i$
at step $i\ge1$, clipping at zero. Total enlargement is $o(m)$
and all windows are in $[0,2R)$. Put
$$
 P_{s,i}=P_{r_i}(A,I_{s,i}),\qquad
 J_i=\sum_s\Pr(P_{s,i}>0).
$$
Then $J\le J_i\le(1+o(1))J$. For a fixed active set the
original occupied indices are the union of $[a,a+M]$ over
active dates $a$, cut down to $[1,R]$. At most two components
are shortened at the boundary, so the number of components is
at most two plus the occupied cardinality divided by $M$.
Enlargement adds $o(m)$ dates per component and $o(m)$ more
at the boundaries. Take expectations and use $m=o(J)$ by (11).

Use (3) at each step and each $s$. In expectation the primed
terms can be replaced by the unprimed ones with relative error
$O((\ln W)^{-2})$ and additive error $O(W^{-3})$. On
$|B-W/2|\le\sqrt W\ln W$ the ratio of the masses at $B,B+d$
is $1+O((\ln W)^{-2})$ by multiplying adjacent ratios, since
$d=O(m)$ and $p<1$. The tails of both laws are smaller than
any negative power of $W$. All potentials are $O(\log W)$ by
singletons, so the exceptional probability in (2) is absorbed.
The expected potentials sum to $O(J\log W)$ at each level.
The expected gain summed over $s$ is therefore at least
$(1/2-o(1))J$ per step. Thus
$$
 \sum_s\mathbb E\phi(P_{s,l})
 \ge\left(\frac1{2\log K}-o(1)\right)J\log m .
 \tag{13}
$$

The windows already off zero at their first integer date
contribute $O(N\sqrt R\log R)=o(J)$ to this sum. Each positive
first date occurs at most once after rounding, and (1) bounds
the expected dates off zero. In the other windows each observed
excursion begins there. Cover by one interval per excursion
**intersected with the window**. Its conditional expected cost
is $O(\log R)$ by (1), and each departure lies in $O(m)$
windows. Hence the sum of the expected $P_{s,l}$ restricted to
windows starting at a tie is $O(mN\log R)$. The occupied windows
of this kind have total probability $(1+o(1))J$. Jensen's
inequality for $\phi$ on this restricted set, with (13), gives
$$
 mN\log R\gg J\,m^{1/(2\log K)-o(1)} .
$$
Taking $\epsilon$ small enough in terms of $\zeta$ contradicts
the assumed upper bound on $N$ by (11). This proves (12).
In particular for any $0<\beta<\alpha_*$,
$$
 \mathbb E N_{[0,\,1+\lceil2\sqrt W\rceil)}
 \gg_\beta(1+W)^\beta .
 \tag{14}
$$
The first departure gives this also for bounded $W$.

## 5. From waits to distance

At each nonabsorbed tie at date $s$ the difference is known.
If it is $2^{W_s}q$ with $q$ odd, the next $W_s$ parities are
common. At $s+W_s$ the shift is $q3^B$ with
$B\sim\mathrm{Bin}(W_s,1/2)$ independent of the fresh site.
Thus (14) applies conditionally. For later use set
$J_s^*=[s+W_s,s+W_s+1+\lceil2\sqrt{W_s}\rceil)$.

For initial shift $k\ne0$ of large height $h$, coalescence
before $T=\lfloor h/2\rfloor$ is impossible by L15406,
Section 3. Thus
$$
 \sum_{s<T}\Pr(D_s=0)\ll_\beta
 \mathbb E\sum_{\substack{s<T\\D_s=0}}
 (1+W_s)^{-\beta}N_{J_s^*}.
$$
Each departure $t$ counted here satisfies $t\ge s$ and
$1+t-s\le4(1+W_s)$. Its total weight is at most
$4^\beta\sum_{s<T,\,s\le t}(1+t-s)^{-\beta}\ll_\beta T^{1-\beta}$.
The expected number of dates off zero is $O(\sqrt T L(k))$
by (1). Adding the bounds for both types of dates gives
$L(k)\gg_\beta(1+h)^\beta$, with bounded heights covered by
the first departure.

For the count of long waits, use only the first tie of each
successive wait, including the initial tie. For waits of length
in $[w,2w)$ the intervals $J_s^*$ are disjoint when $w$ is large.
Indeed the next such departure must follow at least $w$ further
holds. Equation (14) and summation of the conditional expectations
therefore give expected count $O_\beta(w^{-\beta}L(k))$.
Sum dyadically for lengths at least $w$, using the total departure
mean for bounded $w$.

## 6. A bound in probability

For every $0<\rho<\delta/2$ the randomized shift of Section 4
satisfies, for some $\eta_1>0$,
$$
 \Pr(N_{[0,\,1+\lceil2\sqrt W\rceil)}<W^\rho)
       \ll_\rho W^{-\eta_1}.
 \tag{15}
$$
This uses Sections 1–2 only. Choose $\epsilon$ small enough that
$1/(4\log K)>\rho$ and take $r_i=W^{1/2-\xi}K^{-i}$ for
small $\xi>0$, stopping as before at the last $r_l\ge(\ln W)^2$.
Start at $I_0=[0,0]$ and enlarge on the right by $10^5r_i$
at step $i$. Then $I_l\subset[0,\sqrt W]$ for large $W$.
Fix an input $v$ for which the offset bounds of Section 1
hold simultaneously for all $v+q3^b$, $0\le b\le W$, and
$v$. The discarded probability is $O(W^{-3})$ by a union bound.

Let $P_i(b)$ be the cover cost at scale $r_i$ in $I_i$ for
shift $q3^b$. This is nondecreasing from $P_0(b)=1$. Put
$$
 F_i(b)=\min(1,\log P_i(b)-\log P_{i-1}(b)).
$$
For $b,b+d\in[0,W]$ and every $d$ allowed at scale $r_i$ in
Section 1, (3) gives $F_i(b)+F_i(b+d)\ge1$, since capping
nonnegative terms at one preserves this inequality.

On an interval $J$ of dyadic length at least $r_0$ inside
$[0,W]$, partition into dyadic subintervals of length $2^{a_i}$
where
$$
 2^{a_i}\le\epsilon r_i/(100\theta)<2^{a_i+1}.
$$
Use consecutive integer cells starting at the left end of $J$.
Let $G_i$ be the minimum of $F_i$ on each cell. With $d$ the
nearest integer to $(13/4+5\epsilon/4)r_i/\theta$, we have
$G_i(b)+G_i(b+d)\ge1$ for $b,b+d\in J$. Indeed the two
minimizers change the difference by at most $2^{a_i+1}$,
which the range of $d$ permits for large $W$. Summing pairs
contained in any consecutive interval of length $L'$ in $J$
gives a mean of $G_i$ there at least $1/2-O(r_i/L')$.

Choose $\sigma>0$ small. Take a fixed $j$ large enough that
$r_i/2^{a_{i-j}}\ll_\epsilon K^{-j}$ makes the preceding error
less than $\sigma$ for $i>j$. Under the uniform law on $J$, in
each residue class modulo $j$ the successive $G_i$ are measurable
on finer and finer partitions. Apart from the first term, their
conditional means on the preceding partition are at least
$1/2-\sigma$. Subtract these conditional means and use the bounded
martingale difference inequality in each class. Dropping at most
$j$ terms and taking a union bound gives
$$
 \Pr_J\left(\sum_{i=1}^l F_i<(1/2-2\sigma)l\right)
       \ll_{\sigma,\epsilon}\exp(-c_{\sigma,\epsilon}l).
$$
Here $l=(1/2-\xi)\ln W/\ln K+O(\ln\ln W)$.

Cover $|B-W/2|\le\sqrt W\ln W$ by disjoint intervals meeting
this range of a common dyadic length in $[r_0,2r_0)$. These
lie in $[0,W]$ eventually. The ratio of maximum and minimum
binomial masses in each is $1+o(1)$ by the adjacent ratios
since $r_0=W^{1/2-\xi}$. The remaining binomial tail is smaller
than every negative power of $W$. Choose $\sigma,\xi$ so small
that
$$
 (1/2-2\sigma)(1/2-\xi)/\log K>\rho'>\rho .
$$
Then $P_l(B)\ge W^{\rho'}$ outside a probability $O(W^{-c})$
for some $c>0$, uniformly in the retained inputs.

Cover the first $\lceil W^\rho\rceil$ excursions in $I_l$ by
their individual intervals truncated at the horizon, taking
all if fewer occur. Their expected cost is $O(W^\rho\log W)$
by (1) conditionally at each departure. If there are fewer than
$W^\rho$ departures in the larger interval of (15), these
intervals cover $A\cap I_l$. Markov's inequality with threshold
$W^{\rho'}$ proves (15).

Now take $0<\beta<\rho<\delta/2$ and $T=\lfloor h/2\rfloor$
as in Section 5. A tie date $s<T$ with $W_s\ge\sqrt T$ is bad
if $N_{J_s^*}<W_s^\rho$. By conditioning at each $s$ and (15),
the expected number of bad dates is $O(T^{1-\eta_1/2})$.
On $N_*<h^\beta$, tie dates with $W_s<\sqrt T$ number at most
$(1+\sqrt T)h^\beta$ by assigning them to their next departure.
Dates off zero on this event are covered by the first
$\lceil h^\beta\rceil$ excursions truncated at $T$, whose total
expected duration is $O(h^\beta\sqrt T)$ by (1). Thus outside
an event of probability $O(h^{-\eta})$ for some $\eta>0$,
$N_*<h^\beta$ requires at least $T/2$ nonbad tie dates with
$W_s\ge\sqrt T$. By the deterministic weight bound of Section 5
with exponent $\rho$ their number is
$O(T^{1-\rho}N_*)=o(T)$ on this event, a contradiction.

## 7. Spaced indices for an integer shift

For a large integer shift in absolute value put $h=\log|k|$,
$$
 E_k=\{i\ge0:\|k(3/4)^i\|_{\mathbb R/\mathbb Z}\ge1/8\}.
$$
Fix $0<c<1<C$ and $0<\beta<\delta/2$. Let $p_d$ be the
probability of a departure at date $d$. For $i\in E_k\cap[ch,Ch]$
put $t=2i$. There is a fixed $A_0>1$ such that
$$
 1\ll h^{-\beta}\sum_{|d-t|\le A_0\sqrt h}p_d
       +\sum_{d<t-A_0\sqrt h}\frac{p_d}{\sqrt{t-d}} .
 \tag{16}
$$

Take $M=\lceil C_1\sqrt h\rceil$ for a sufficiently large fixed
$C_1$. The interval $I_0=[t-M,t]$ contains activity with
probability bounded below. Indeed
$\Pr(i-\sqrt h\le J_t(v)\le i)\gg1$ by the binomial law.
If there is no activity in $I_0$ then the distance of
$k3^{J_t(v)}/2^t$ from an integer is bounded by the absolute
difference of offsets. Its square root on this event has
expectation $O(\kappa^M)$ as in Section 4. On the count event
multiplying by the integer $3^{i-J_t(v)}\le3^{\sqrt h}$ yields
a distance at least $1/8$ by the choice of $i$. Thus the chance
of the count event without activity is
$O(3^{\sqrt h/2}\kappa^M)=o(1)$.

Take $W=i$ and couple inputs for different first counts. For
each $b$ choose a uniform prefix of $W$ parities with $b$ ones
and append the same independent fair parity stream for every
$b$. The parity bijection gives inputs $v_b$. For independent
$B\sim\mathrm{Bin}(W,1/2)$ the input $v_B$ is Haar. The other
row for each $b$ is $v_b+k$.

For $b,b+d$ the first counts differ by $d$ at every date after
$W$ and have identical increments. On a common inactive gap
the leading terms in the congruences of Section 1 are therefore
$3^{J_s(v_b)}k$ and $3^{J_s(v_b)+d}k$. This gives (4) for the
corresponding numerator differences. Inside each complete group
the first counts have identical increments, so $Z'=3^d Z$
still follows. Use the bound $2^{(\ln W)^3}$ on both rows'
offsets through $3W$ for every $|b-W/2|\le2\sqrt W\ln W$.
Before conditioning, failure costs $O(W2^{-(\ln W)^3/2})$ by
the square-root estimate of Section 1. Each conditioning event
has mass at least $\exp(-O(\ln^2 W))$ by Stirling, so even
after the union over indicated $b$ failure costs $O(W^{-3})$.
Stop refinement at $r_l\ge(\ln W)^5$, so the additional offset
cost is still $o(r_l)$ in logarithms.

Use the scales of Section 6 with this cutoff, enlarging $I_0$
at both ends. Every interval lies in $[W,3W]$ and the final one
in $[t-2M,t+M]$ for large $h$. Where $P_0(b)=0$ set all
$F_i(b)=1$, and elsewhere use the same capped log increments.
The pair inequality remains true on the enlarged central range,
and all dyadic intervals meeting the central range lie in it.
The proof of Section 6 then shows, for any $\beta<\rho<\delta/2$,
that $\Pr(P_l(B)\ge W^\rho)\gg1$, using the positive probability
of initial activity. No independence of the different $v_b$
is required.

Take $A_0=10(C_1+1)$. By (1) and the excursion tail the chance
of an excursion starting before $t-A_0\sqrt h$ entering the
final interval is bounded by a constant times the second sum
of (16). All other observed excursions start at
$|d-t|\le A_0\sqrt h$. The expected cost of covering their
intersections with the final interval is
$O(\log h\sum_{|d-t|\le A_0\sqrt h}p_d)$. Use Markov at
$W^\rho$, absorbing the logarithm since $\rho>\beta$. This
proves (16).

Suppose $n$ indices there have mutual separation at least $ch/n$.
If necessary retain $\lfloor h^{1/2-\beta}\rfloor$ evenly indexed
members of the sorted list. They still have separation at least a
constant times $h$ divided by their new number. Thus assume
$n\le h^{1/2-\beta}$. Sum (16) over the selected indices. For
each $d$ the near terms cost $O(h^{-\beta})$ times $p_d$.
The nearest far term costs $O(h^{-1/4})$ times $p_d$ and the
other far terms at most
$O(\sum_{j=1}^n(jh/n)^{-1/2})=O(n/\sqrt h)$ times $p_d$.
Thus $n\ll(h^{-\beta}+n/\sqrt h)L(k)$, giving
$L(k)\gg\min(nh^\beta,\sqrt h)$ also before thinning.
