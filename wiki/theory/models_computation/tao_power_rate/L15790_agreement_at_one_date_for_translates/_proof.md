---
name: theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/_proof
desc: |
  Localize the cover of active dates on an arbitrary event.
  Charge old excursions by their first return. Bracket the
  stopped fair date and transfer a finite survival test.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/_proof

***

Use the [statement's notation](_index.md). We assume the
finite-place rational Subspace Theorem as stated there.
Sections 6 and 7 also use L15409. First we prove (1) on
fair low bits. Put $T_*=h/\gamma$ and $W=\sqrt h$.
We use many intervals of length comparable to $W$ at
different distances before $T_*$. A path with a persistently
small gap would need too many departures from ties.

## 1. The gap walk

The prefix at date $t$ consists of the first $t$ low bits.
Write the two rows as $x_1=x$, $x_2=x+k$. For either row,
with $j_i(t)=J_t(x_i)$,
$$
 T^t x_i=2^{-t}3^{j_i(t)}x_i+U_i(t),\qquad
 U_i(t+1)=(3^e U_i(t)+e)/2,
$$
where $U_i(0)=0$ and $e$ is its next parity. Given the
prefix, each current site is affine with odd slope in
the unread integer. Hence each row separately has fair
independent parities. At a count tie site equality is
known from the prefix. Whether the next parities differ
is also known. On a difference the gap moves by a fresh
fair sign, otherwise it holds. This realizes a simple
symmetric walk at moves and a martingale in calendar time.

At a nonzero absolute gap $j$ the current sites in order
of decreasing count have the form $3^j y+I,y$ with $I$
integral and $y$ fair on fresh low bits. At least $l$ holds
require $(3^j-1)y+I=0\bmod 2^l$, since equal parities
multiply a site difference by an odd factor divided by two.
Squaring successively gives $v_2(3^j-1)\le2+v_2(j)$.
Summing the resulting geometric tail gives a mean wait
through the next move at most $4+v_2(j)$.

After a departure from zero the duration to the next zero
has conditional tail $O((1+l)^{-1/2})$ at length $l$.
Indeed kill the absolute walk from one at zero or
$m=\lceil\sqrt l\rceil$ for $l\ge1$. Its upper exit
probability is $1/m$. From $i$ the expected number of visits
to $j$ before exit, counting in moves, is
$2\min(i,j)(m-\max(i,j))/m$ by the second difference
equation with zero boundary values. From one this is at
most two. Including waits gives expected duration $O(m)$
since $\sum_{j\le m}v_2(j)\le m$. Apply Markov's inequality.
From any starting gap, before hitting zero the expected
number of dates at level $j>0$ is at most
$2j(4+v_2(j))$ by letting $m$ increase.

## 2. Positions near contraction

Write $\|y\|$ for the distance to the nearest integer.
First take any $z>0$, $S=\log_{4/3}z$, $\lfloor S\rfloor\ge m$.
For $0\le i\le m$ round $z(3/4)^{\lfloor S\rfloor-i}$ to
the nearest integer $Y_i$. Then $Y_0=1$ and
$$
 a_i=3Y_i-4Y_{i-1},\quad |a_i|\le3,\qquad
 4^m+\sum_{i=1}^m4^{m-i}3^{i-1}a_i=3^m Y_m.                    \tag{5}
$$
Fix any sufficiently large integer $P$. For all sufficiently
large $m$ uniformly in $z$, at least $P/1000$ nonzero
positions in $[m/1000,m]$ can be taken $m/P$ apart.

Otherwise group the nonzero terms including position zero,
cutting at gaps greater than $m/P$. The group widths sum
to at most $m/100$ since a maximal separated set of size
$f<P/1000$ covers the late positions at radius $m/P$.
Enlarging by another $m/P$ and including the enlarged
initial interval gives total length at most
$m/1000+(4f+2)m/P$. There are at most $P+1$ groups.
The sum on $[l,r]$ has form
$$
 Z=4^{m-r}3^{(l-1)_+}b,\qquad |b|\ll 4^{r-l},\qquad
 b\in\mathbb Z,\quad 4\nmid b .
$$
The bound follows by a geometric sum and the last term
gives the nonzero residue modulo four.

Use the group sums as coordinates at infinity and two.
At three replace the first by the sum. The product of
absolute values is at most $C^{P+1}3^{-m}4^{m/100}$ by
(5), since the first group begins at zero. The sup norm
is $O(4^m)$. In dimension one this contradicts the product
formula. Otherwise the assumed Subspace Theorem with
exponent $1/2$ gives a fixed rational relation along a
subsequence of fixed dimension if failures persist.
The binary valuations are separated by at least $2m/P-1$,
so the terms of that relation have a unique smallest
valuation for large $m$. This is impossible.

Fix $C_*>0$ and allow any integer $|q|\le C_* W$.
For each sufficiently large fixed $A$ depending on $C_*$
put $D=AW$, $m=\lfloor D\rfloor$, $P=\lfloor A/20\rfloor$.
Take $z=k3^q$, so $2S=T_*+\theta q/\gamma$.
A nonzero discrepancy in (5) needs at least one of its
two rounding errors to have magnitude at least $1/7$.
Thus for large $h$ there are $\asymp A$ centers $c=2s$
at pairwise distances at least $20W$ with
$$
 T_*-3D\le c\le T_*-D/1000,\qquad
 \|k3^{s+q}/4^s\|\ge1/7 .                                      \tag{6}
$$
Indeed $T_*-c=2i-\theta q/\gamma+O(1)$ and we can require
$\theta C_*/\gamma<A/2000$. The implied count constants
are absolute. Always take only a fixed finite list of
these magnifications before sending $h$ to infinity.

## 3. Free points on a family of graphs

Here is a local integral estimate for the rounding step.
Let $P$ now be a continuous piecewise linear function on
the real line with slopes in $[.7,.9]$. Put
$F_3(t)=P(t)+v$, $F_\infty(t)=t-F_3(t)$ for a parameter $v$.
For $\xi\in\mathbb Z[1/3]$ put
$$
 \begin{aligned}
 b_3(\xi)&=-\theta v_3(\xi),&
 b_\infty(\xi)&=\log(64|k+1/2-\xi|),\\
 R_\xi&=\min(4s,v_2(\xi)),&
 L_\xi&=\max_{a=3,\infty} F_a^{-1}(b_a(\xi)).
 \end{aligned}
$$
At zero use $b_3=0,R_0=4s$. For a common point $t$ of
two closed intervals $[L_\xi,R_\xi]$, the difference of
the records has product of absolute values at two, three,
and infinity at most $2^{-t}2^{F_3(t)}2^{F_\infty(t)}/32$.
It must vanish by the product formula. The real and
denominator bounds give local finiteness in $(t,v)$.
A point outside the open intervals is called free.

Let $x$ be free at $v_0$ and take $D\ge4$. Center intervals
$H_0,V$ at $x,v_0$ with lengths $D/2,D/1000$.
Clip record intervals to $H_0$ and denote the lengths by
$\ell_\xi(v)$. For $1\le d\le D/4$ and fixed $\eta>0$ we claim
$$
 M_v(d)=|H_0|-\sum_\xi(\ell_\xi(v)-d)_+,\qquad
 \int_V M_v(d)^{-1}\,dv\ll_\eta(D/d)^\eta .                     \tag{7}
$$
The right endpoints are fixed and the left endpoints are
$10$-Lipschitz in $v$. No clipped length exceeds $7|H_0|/8$,
since at $v_0$ none exceeds half. Also
$|\partial_v\ln M_v(d)|\le10/d$ almost everywhere since
each length above $d$ contributes $d$ to $M_v(d)$.

**A gap estimate.** Fix $A,K>1$, $\rho>0$. At a common $v$
order any list of $m\ge2$ intervals with clipped lengths
at least $u/K$ and $L_m-R_1\le Au$. Use original endpoints
and put $d_{ia}=F_a(L_i)-b_a(\xi_i)\ge0$.
For all sufficiently large $u$,
$$
 \sum_{a=3,\infty}\left(\sum_i d_{ia}
  -\max_i\{d_{ia}-F_a(L_i)+F_a(L_1)\}\right)
 \le \sum_{i<m}(L_{i+1}-R_i)+\rho u.                           \tag{8}
$$
Take coordinates $\xi_i-\xi_1$ for $i>1$. At each place use
the $m-1$ differences from the record minimizing the respective
entry in $(-R_i,b_3(\xi_i),b_\infty(\xi_i))$. These are
independent rational forms. Their log product in absolute
value is at most the sum of the entries less the three minima.
By $F_3+F_\infty=t$ this is the gap sum minus the left side
of (8). Multiply all coordinates by
$2^{-R_1}3^{\max_i b_3(\xi_i)/\theta}$. This preserves the
product and gives integers of sup norm at most $2^{Au}$
since $\max_i b_a(\xi_i)\le F_a(L_m)$. For $m=2$ the product
formula suffices. Otherwise a sequence of violations permits
fixed $m\le AK+2$ and fixed minimizing indices. By the
Subspace Theorem with exponent $\rho/(2A)$ a subsequence
satisfies a fixed nonzero relation on the records with
coefficient sum zero. The first nonzero term precedes the last
record. Its binary valuation is uniquely smallest for large
$u$ since successive $R_i$ differ by at least $u/K$ and
only the last record can be zero or capped. This proves (8).

**Counting scales.** Put $U=M_v(u)/u$. Let $f_v(u)$ be
the number of lengths above $u$ divided by $U$. It is in
$[0,1]$ and equals the logarithmic derivative in scale of
$M_v(u)$ almost everywhere. Choose small $\delta>0$, then
large integers $B,K$ in that order. Take $A=10/\delta$,
$\rho=1/(2B)$. At scales above the threshold in (8) and
below $\min(D/1000,\delta |H_0|/8)$ consider
$$
       f_v(u)>\delta,\qquad M_v(u/K)\le B^{-2}M_v(u).
$$
Then at least $\delta U/4$ records of length above $u$
have total slack $\sum_a d_{ia}<u/B$.

Indeed a sole long record is impossible since
$M_v(u)\ge|H_0|/8$ in that case. Pair each long record
after the first with the preceding long record. More than
$\delta U/2$ pairs result. At most $U/A$ have intervening
distance greater than $Au$ by summing these distances.
For each other pair insert every intervening record of
clipped length at least $u/K$. The left side of (8) pays
at least $\sum_a\min(d_{ma},u/10)$ since $L_m-L_1\ge u$
and the graph slopes are at least $1/10$. A final slack
of at least $u/B$ therefore costs at least $u/(2B)$ in
gaps. All the gaps so used total at most $M_v(u/K)$.
Clipping leaves internal gaps unchanged. At most $2U/B$
pairs pay, proving the claim.

Call the event of this many small slacks $E_u$. In any
parameter interval of length $u$ in $V$ at most
$O(\min U)$ records are long somewhere. Indeed $U$ varies
by a bounded factor by the derivative bound. A record long
somewhere has length above $u/2$ on a fixed fraction, and
at most $2U$ do so at any point. Small slack confines $v$
within $O(u/B)$ of $b_3-P(b_3+b_\infty)$ since the total
slack equals $L_\xi-b_3-b_\infty$. Thus only $C_\delta$
of the $B$ equal children can meet $E_u$, by counting
incidences. This bound is independent of $B,K$.

Integrate $f_v(u)\,du/u$ from $d$ to $|H_0|$ to get
$\ln(|H_0|/M_v(d))$. Excluded end scales cost a bounded
amount depending on the fixed parameters. The range
$f_v\le\delta$ costs at most $\delta\ln(D/d)$. Scales
with $M_v(u/K)>B^{-2}M_v(u)$ cost at most $2\ln B$
per interval $[dK^i,dK^{i+1}]$ by integrating up to
their supremum and using monotonicity.

The remaining integral is bounded by that of $1_{E_u}$.
For upper cutoff $u_0$ use $u=u_0 B^{-i-z}$, $i\ge0$,
$z$ uniform on $[0,1]$, down to the lower cutoff.
The latter integral equals $\ln B$ times the mean count
of those events. For each $z$ cover $V$ by intervals of
the first length inside $V$ with at most one overlapping
end piece. Subdivide successively, multiplying weight by
$B$ on children meeting the event and by one elsewhere.
Integrated weight grows by at most $1+C_\delta$ each time.
Jensen's inequality in $z$ therefore bounds the average
over $V$ of the exponential of this last integral by
$$
          2(1+C_\delta)^{1+\ln(D/d)/\ln B}.
$$
Choose $\delta,\ln(1+C_\delta)/\ln B,2\ln B/\ln K$ each
below $\eta/3$. This proves (7), uniformly in the graph
and location.

## 4. Localization on a prescribed event

Call a date $r$ marked if
$\|k3^{j_1(r)}2^{-r}\|\ge1/256$. For a set of dates let
its cost be the least sum of $|J|^{2/3}$ over covers by
integer intervals $J$, using cardinality. At a center
$c=2s$ of (6) put $l=\lfloor\sqrt s\rfloor$ and let $C_s$
be the cost of the marked dates in $[c-l,c+l]$.
Eventually $W\le l\le2W$.

For **any** event $E$ of probability at least $\epsilon>0$,
possibly depending on both rows and their future, we can
choose a single integer $q=O_\epsilon(W)$ in (6) so that
$$
           \mathbb E[1_E C_s]\gg_\epsilon W^{2/3}              \tag{9}
$$
at each center for any fixed finite list of sufficiently
large $A$. The constant is independent of the list.

Indeed put $Z_r=j_1(r)-r/2$, $t_*=\lfloor T_*\rfloor$.
Except on probability below $\epsilon/4$, $|Z_{t_*}|$
is at most a fixed multiple of $W$ by its variance.
Cover that range with boundedly many intervals of radius
$W/(10^5\theta)$ about integers. In one, centered at $q$,
the portion $E'$ of $E$ has probability at least
$\epsilon'>0$ depending only on $\epsilon$. Use this
$q$ to locate the centers.

Fix one center. Expose the first row's parity increments
from $t_0=c-2l$ through $c+2l$, leaving $j_1(t_0)$
independent. Interpolate
$\theta(j_1(r)-j_1(t_0)+t_0/2)$ at spacings
$\lceil C\log l\rceil$ with $C$ sufficiently large,
exposing extra increments to complete the last block.
Extend linearly at both ends. Except on probability $o(1)$
the graph $P$ has slopes in $[.7,.9]$ by binomial tails.
Its interpolation error at integers is $O(\log l)$.
Use §3 with $x=c$, $D=l$ and $v_0=\theta(s+q)-P(c)$.
The point $c$ is free. Otherwise $\xi3^{s+q}/4^s$ is
integral within $1/64$ of $(k+1/2)3^{s+q}/4^s$, impossible
by (6) since $3^{s+q}/4^s$ is exponentially small in $h$.

Choose a uniform real $v$ in $V$. At each stage of §3
split the current parameter interval into $R$ equal parts
for a sufficiently large fixed integer $R$. Set $d=D/R$
and continue while $d\ge1$. For each child center $v'$
take a maximal $8d$-separated set of free points in $H_0$
at $v'$. There is at least one. If $x$ becomes covered,
the new left endpoint is within $10D/1000$ of $x$.
The number $b(v')$ satisfies $M_{v'}(d)\ll d\,b(v')$.
The free part is within $8d$ of the chosen points, and
each covered interval contributes at most the length
within $d$ of a free endpoint, allowing $2d$ extra at
the boundary. By the parameter derivative bound and (7),
$$
 \mathbb E_{v'} b(v')^{-1}
   \ll \frac d{|V|}\int_V\frac{dv}{M_v(d)}
   \ll R^{-19/20}\le R^{-9/10}.
$$
In the child containing $v$ choose one of these points
uniformly using fresh coins. It becomes $x$, the child
becomes $V$, its center becomes $v_0$, and $D$ becomes
$d$. The unrevealed parameter stays uniform in that child.

For fixed $v$, the probability of a chosen branch down to
level $j$ is a product $w_j$ of inverse branching numbers.
Averaged over both the parameter and the chosen branch,
$\mathbb E w_j\le R^{-9j/10}$. Discard paths where some
$w_j>\Lambda R^{-3j/4}$. The mean discarded mass is
$O(1/\Lambda)$ by Markov's inequality and a geometric sum.
For fixed $v$ an interval of length $u\ge1$ gets retained
mass $O_R(\Lambda(u/l)^{3/4})$. Indeed the descendants
at a scale $d$ stay within $d/3$ of their point and
different siblings are separated by $8d$. For $u\le l$
use the smallest available scale at least $u$.

Round $v$ to the nearest $\theta(j-t_0/2)$ and provisionally
set $j_1(t_0)=j$. The terminal graph $F_3$ differs from
$\theta j_1(r)$ by $O_R(\log l)$ at integer dates in the
window. Each terminal point $x$ lies within $O_R(\log l)$
of a marked date. Otherwise in a surrounding integer
interval $[a,b]$ of sufficiently large such radius the
nearest integers $m_r$ to $k3^{j_1(r)}2^{-r}$ satisfy
$2m_{r+1}=3^{j_1(r+1)-j_1(r)}m_r$ since $(2+3)/256<1$.
Thus $\xi=m_r2^r3^{-j_1(r)}$ is constant there. We have
$R_\xi\ge b$, $b_3(\xi)\le\theta j_1(a)$, and
$b_\infty(\xi)\le a-\theta j_1(a)$ since $3^{j_1(a)}2^{-a}$
is exponentially small. Both graph slopes are at least
$1/10$, giving $L_\xi<x<b$, impossible. The dates used
lie in $[c-l,c+l]$ since cumulative motion is at most $l/3$.

Move the mass to these marked dates. An interval of $u$
dates, $1\le u\le3l$, gets at most
$$
 O_R\left(\Lambda((u+\log l)/l)^{3/4}\right)
       =O_R\left(\Lambda(u/l)^{2/3}\right).
$$
Outside a fraction $O(1/\Lambda)$ of parameters the
retained mass is at least half. A cover then costs
$\gg_R l^{2/3}/\Lambda$. Every parameter rounding to the
same $j$ gives the same marked set. Thus if this cost bound
fails, the **whole** rounding cell is bad, up to endpoints.
At most $O(l/\Lambda)$ full cells inside $V$ can fail.
For these fixed increments the independent binomial law
of $j_1(t_0)$ has largest atom $O(1/W)$, so the probability
of landing in a bad full cell is $O(1/\Lambda)$.

Only now restrict to $E'$. The actual cell center differs
from $v_0$ by $\theta(Z_c-q)+O(\log l)$. The difference
$Z_c-Z_{t_*}$ is $o(W)$ in probability without conditioning,
since the time span is $O_{\rm list}(W)$. Hence on $E'$
the whole cell is inside $V$ except on probability $o(1)$.
Choose $\Lambda$ using only $\epsilon'$ so that the loss is
below $\epsilon'/2$ for large $h$. This proves (9) for
each window, without requiring simultaneous success.

## 5. The stopped gap

Fix $M,B_0\ge1$, $L=\lfloor T_*-B_0W\rfloor$. Stop at the
first $r\le L$ with $|D_r|\ge M\sqrt{T_*-r}$, writing
$\sigma=\infty$ if there is none. For $i<L$ let
$H_i=\{\sigma>i,D_i=0,D_{i+1}\ne0\}$, $e_i=\Pr(H_i)$.
The drift of the absolute gap is the conditional probability
of departure from zero. With $r=\sigma\wedge L$,
$$
 \sum_{i<L}\frac{e_i}{\sqrt{T_*-i}}
    \le\mathbb E\frac{|D_r|}{\sqrt{T_*-r}}\le M+1              \tag{10}
$$
for large $h$. The weights increase, and the first crossing
overshoots in absolute gap by at most
$1+M(\sqrt{T_*-r+1}-\sqrt{T_*-r})$.

Suppose $E=\{\sigma=\infty\}$ has probability at least
$\epsilon>0$ on a subsequence. Apply §4 with $A$ increasing
by factors $10^5$ from a sufficiently large fixed value
depending on $B_0,\epsilon$. For $D=AW$, all windows of (6)
lie in $[T_*-3.1D,T_*-D/2000]\subset[0,L-1]$.

**Excursions already in progress.** Put $a_D=\lfloor T_*-4D\rfloor$.
Let $b_D$ be the probability of $\sigma>a_D$ with a nonzero
gap at $a_D$ whose current excursion began by a departure
at $i\le T_*-5D$. We claim $\sum_D b_D\ll_M1$.

On this event the gap has size at most $3M\sqrt D$.
Conditionally on the prefix there is chance bounded below
in terms of $M$ to return to zero in
$K_D=(a_D,a_D+\lfloor D/2\rfloor]$, ignoring later stopping.
From the current level try to go down a distance
$r=\min(|D_t|,\lceil\delta\sqrt D\rceil)$ before going
up the same distance. By §1 this has probability $1/2$
and the mean time to either exit is
$O(r^2+r\log(2+M\sqrt D))$. Indeed the Green function
is at most $2r$ and the valuations on a consecutive list
of $2r$ positive levels sum to $O(r+\log(2+M\sqrt D))$
by counting multiples of powers of two. Allowing four
times the bound leaves probability at least $1/4$ for a
downward exit. At most $1+3M/\delta$ successes suffice.
For small fixed $\delta$ depending on $M$ and large $D$
the allowances fit in $D/2$.

Write $R_i$ for the next return after a departure at $i$.
For each $i$ the possible return intervals are disjoint.
Also $a_D-i\ge (T_*-i)/6$ for the departures counted.
Thus
$$
 \sum_D b_D\ll_M
 \sum_i\Pr(H_i,\ R_i-i\ge (T_*-i)/6)
 \ll\sum_i e_i/\sqrt{T_*-i}\ll_M1
$$
by the conditional duration tail in §1 and (10).

**One window.** For $[a,b]=[c-l,c+l]$ as in §4 we have
$$
 \frac{\mathbb E[1_E C_s]}{W^{2/3}}
 \ll b_D+W^{-2/3}
    +\sum_{T_*-5D<i\le b}\frac{e_i}{\sqrt{W+|c-i|}}.           \tag{11}
$$
Pay for the full window on the preceding event of probability
$b_D$. Otherwise on $E$ all excursions meeting the window
started in the displayed range. Cover by their intersections
with it. For $i<c-2l$ use the full cost times the probability
of surviving to $a$. Later departures have conditional
expected cost $O(W^{2/3-1/2})$ by summing the duration tail
truncated at $2l+1$. Both bounds give the stated terms.

For marked ties use singletons. Put
$$
 V_t=\frac{U_2(t)-3^{D_t}U_1(t)}{1+3^{D_t}}.
$$
At a marked tie $|V_t|\ge1/512$ by integrality of the
site difference. In updating $V_t$ the additive term is
bounded by one and vanishes on a hold at zero. The
multiplier has conditional mean square root at most
$\kappa=(1+\sqrt3)/(2\sqrt2)<1$. On holds its values
are $1/2,3/2$ equiprobably. On moves they are
$(3/2)/(1+2z),(3/2)/(3-2z)$ with $z=3^{D_t}/(1+3^{D_t})$.
Convexity bounds the average of their square roots by
the endpoint value. Hence $\sup_t\mathbb E\sqrt{|V_t|}<\infty$.

Choose $\rho>0$ with $\kappa e^\rho<1$ and put
$Q_t=\mathbb E[1_{\sigma>t}e^{-\rho|D_t|}\sqrt{|V_t|}]$.
Using $1_{\sigma>t+1}\le1_{\sigma>t}$ gives
$$
 Q_{t+1}\le\kappa e^\rho Q_t+
 e_t+\mathbb E[1_{\sigma>t,D_t\ne0}e^{-\rho|D_t|}].
$$
The expected weighted occupation up to return from any
nonzero gap is bounded by
$\sum_{j\ge1}2j(4+v_2(j))e^{-\rho j}<\infty$.
Sum the recursion on the window, charging once for
an excursion present at $a$ and once per new departure.
Since $Q_a=O(1)$ the expected tie cost on $E$ is
$O_\rho(1+\sum_{i=a}^b e_i)$. This proves (11).

Average (11) over the $\asymp A$ centers. For fixed $i$
the $j$th nearest is at distance $\gg(j-1)W$ for $j\ge2$,
so the kernel averages to $O(D^{-1/2})$. Thus (9) gives
$$
 1\ll_\epsilon b_D+W^{-2/3}
      +\sum_{T_*-5D<i\le T_*-D/2000}\frac{e_i}{\sqrt{T_*-i}} .
$$
The summation ranges are disjoint over $D$. By (10) and
the bound on $\sum b_D$, summing over a sufficiently large
fixed number of magnifications then taking $h\to\infty$
is impossible. Hence the threshold is hit with probability
tending to one for each fixed $M,B_0$.

Take $B_0>B+1$. After a hit the remaining time through
$T_*+BW$ is at most $2(T_*-\sigma)$. The martingale
maximal inequality bounds the conditional chance of
losing half the absolute gap by $O(M^{-2})$. Otherwise
the minimum in (1) is at least $M\sqrt{B_0W}/2$.
Let $M$ grow after the limit in $h$. This proves (1).

## 6. From a random fair deadline to one date

Write $\Delta=N-h$ with $h=\log k$, and retain $H,p$
from the statement. Use
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
with its arithmetic hypothesis. On fair bits let
$$
 S=\inf\{t:t-\theta j_1(t)\ge h\},\qquad
 \Phi(k,u)=\mathbb E\operatorname{erf}
            \left(W_k\sqrt{\gamma/(1+u)}\right),
$$
where $W_k$ is the limit of the conditional mean of
$|D_t|$ given the prefix through $S$, as $t\to\infty$.
It dominates $|D_S|$ by the submartingale property.
By the sections on contraction and counting shifts of the
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_proof|proof of L15409]],
$$
 \begin{aligned}
 \Phi(k,u)&\gg(1+u)^{-1/2} \quad(u\ge0),\\
 \Pr_{\rm fair}(\tau>S+\lfloor u/\gamma\rfloor)
      &\sim\Phi(k,u)\quad(u\to\infty).                          \tag{12}
 \end{aligned}
$$
In the second line take sample scale $k2^u$. The same
equivalent holds for permanent integer disagreement on
initial segments at this scale.

**Integer labels before changing deadlines.** For
$\Delta\to\infty$ write $I=[a,b]$. Apply L15409 on
initial segments at $aX,bX$ and subtract the two
unnormalized measures. Both scales eventually exceed $k$.
Concavity of the error function on the positive half-line
gives, for $0\le v\le u$,
$$
  1\le\Phi(k,v)/\Phi(k,u)\le\sqrt{(1+u)/(1+v)} .
$$
Thus both equivalents are $\sim\Phi(k,\Delta)$.
Endpoint errors of order $1/X$ are negligible by (12).
The joint label masses on permanent disagreement on $XI$
therefore equal $\Phi(k,\Delta)(\mu\otimes\mu+o(1))$
in total variation. Unequal labels with finite agreement
have mass $o(\Phi(k,\Delta))$.

For bounded $\Delta$ use the
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/phases|two-phase estimate]]
of L15409 with equal scales and $k/X$ bounded away
from zero. The floors on uniform $z\in I$ are
$\lfloor Xz\rfloor,\lfloor X(z+k/X)\rfloor$, giving the
integer sampler up to endpoint errors. As in the single-label
and comparable-shift arguments there, finite Fourier inversion
on each quotient and marginal tightness give the unconditioned
product limit in total variation. In detail the characters
on a fixed base label, set to zero elsewhere, obey the two
phase recursions away from the finite set. Nontrivial ones
have zero mean, and trivial ones can be centered. Tightness
follows by domination on a fixed larger initial segment.
Temporarily take the finite set empty and on each component
choose a quotient of order $m$. On an escaping path use time
modulo $m$. On a cycle of vector $(l,j)$ use
$(t,r)\mapsto(lr-jt)/\gcd(l,j)\bmod m$. This is onto
and kills the cycle vector. Agreement forces equal readings
and equal component, whose limiting joint probability is
at most $1/m$ since each reading is uniform. Let $m$ grow.
Permanent disagreement thus has probability tending to one,
so the original labels also have the required conditional law.

**Near the sample scale.** If $\Delta=O(\sqrt N)$, (1)
at $H$ gives $p\to1$. For all $h\to\infty$,
$S=h/\gamma+O_{\Pr}(\sqrt h)$
by the maximal estimate for the centered binomial walk
through $\lceil2h/\gamma\rceil$. Indeed the deviation
through that horizon is at most $C\sqrt h$ except with
probability $O(1/C^2)$, and the first crossing overshoots
by less than one. Thus (1) implies
$|D_S|/h^{1/4}\to\infty$ in probability, by using first a
fixed large window and then increasing it. It follows that
$\Phi(k,\Delta)\to1$. The preceding integer results for
bounded or diverging $\Delta$ now suffice since disagreement
at $H$ includes permanent disagreement.

**Farther below the sample scale.** Suppose
$\Delta/\sqrt N\to\infty$. Set
$$
 R=(\Delta\sqrt N)^{1/2},\qquad m=\lfloor(N-4R)/\gamma\rfloor.
$$
Then $\sqrt N=o(R)$ and $R=o(\Delta)$. Keep both fair
counts within $R$ of half the date through
$\lceil2N/\gamma\rceil$. The probability discarded is
$O(\exp(-cR^2/N))$ for some absolute $c>0$ by the
exponential maximal inequality for either fair parity row.
This is $o(\Phi(k,\Delta))$. Indeed if $h<N/2$ use (12).
Otherwise $|D_S|\ge h^{1/4}$ with probability tending to
one as above, giving
$$
             \Phi(k,\Delta)\gg N^{1/4}/\sqrt\Delta .
$$
This last comparison is needed even for arbitrarily slow
divergence of $\Delta/\sqrt N$.

On the retained event the crossing occurs within the
controlled horizon, with $|\gamma S-h|\le\theta R+1$
by the overshoot bound, also when $k=1$. Thus
$$
 S+\lfloor(\Delta-8R)/\gamma\rfloor
       \le m\le H\le S+\lfloor(\Delta+8R)/\gamma\rfloor .
$$
Apply (12) to the two outside random dates, using the
same fair process at both. Their equivalents agree to
relative error $o(1)$ by concavity. We obtain
$$
           p_m:=\Pr_{\rm fair}(\tau>m)
                 \sim p\sim\Phi(k,\Delta).                     \tag{13}
$$

More generally, for any deterministic $r=H+o(\Delta)$
in this range,
$$
                    \Pr_{\rm fair}(\tau>r)\sim p .
$$
For this comparison alone replace $R$ in the two outside
dates and the count tolerance by $\max(R,|r-H|)$, which
is still $o(\Delta)$. The error bound only improves and
the two dates now bracket $r$.

## 7. The integer deadline

Continue in the range of (13). It remains to show
$\Pr_x(\tau>H)\le p_m+o(p_m)$. This needs a finite-time
transfer. The permanent comparison alone would give
only a lower bound.

At a fair prefix of length $t$ let
$$
 w_i=N+\log|I|-t+\theta j_i(t),\qquad
 w=\min_i w_i,\quad g=|D_t|.
$$
Stop at $m$, on the first violation of the count tolerance
$R$ in §6, or on first reaching $g\ge w^{.58}$, whichever
comes first. Include the last step. At all visited nodes,
$$
 \begin{aligned}
 |w-(N-\gamma t)|&\le\theta(R+1)+\big|\log|I|\big|,\\
 w&\ge 2R,\qquad g\le w^{.58}+2,\qquad
 t+\lfloor w/4\rfloor\le H
 \end{aligned}                                                  \tag{14}
$$
for large $N$. Indeed $N-\gamma t\ge4R$, and $w,g$
each change by at most one per step. In particular the
upper estimate on $w$ is at most twice $N-\gamma t$.
The size of $k$ does not affect these inequalities.

Use the [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart|prefix experiments]]
of L15409. With $k_1=0,k_2=k$, the intervals are
$$
            2^{-t}3^{j_i(t)}(XI+k_i)+U_i(t).
$$
Draw a uniform integer from the lower-count interval and
obtain the other site by the affine relation of §1.
These restarted experiments need not be the conditional
integer samples. Test disagreement at date $H$ using the
counts so far and $H-t$ more steps. Splitting the lower
integer by parity costs $O(2^{-w})$ against a fair split.
Each child lower site is uniform in its new interval
in one class of step one or three. Indeed both updated
sites are affine in the old lower integer with slopes
$3^{j_i(t+1)-\min_a j_a(t)}/2$, so on the parity class
the smaller stride is three to the increase of the
minimum count. The other site obeys the new ordered
relation even if the order changes.

At a child of height $w'$ and gap $g'$ use the
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|fixed-list residue estimate]]
of L15409 at delay $n=\lfloor w'/4\rfloor$, with modulus
three, slopes $1,3^{g'}$, exponent $.8$, and no prescribed
bits. The slope bound $3^{g'}\le 2^{n^{.8}}$ follows from
(14). The intercept is unrestricted. The error in the joint
sites and counts at that delay is $O((w')^{-6})$. By (14)
this record determines the test. Thus replacement by the
full child experiment costs that much even at a stopping
child. Telescoping from the root to the stopped nodes costs
$O_I(N R^{-6})=o(p_m)$ by (12) and (13). Only the final
test is transferred, with no assertion about the intermediate
sites during a delay.

At any absorbed fair node the restarted sites coincide
and the test is zero. Tolerance violations cost $o(p_m)$.
At a gap stop at $t$ the fair chance of a subsequent tie
through $m$ is $O((m-t)/g^2)=O(R^{-.16})$ by the martingale
maximal inequality and (14). Since a gap stop precludes
earlier agreement, all gap stops together have mass at
most $p_m/(1-O(R^{-.16}))$. The stopped upper bound
therefore counts at most the fair surviving mass at $m$
plus $o(p_m)$ for gap stops that would have agreed by $m$,
and the preceding errors. This proves the required upper
bound.

Equations (12) and (13) and the permanent lower bound
give (2). The two conditioning events differ by probability
$o(p)$, proving (3) for the finite event as well. The
subsequence alternatives cover every sequence of shifts,
so the errors are uniform. Finally take the finite set to
include the exceptions of $f$. Its value is determined by
the base label since it is constant up to the first hit
and on meeting paths that both avoid the set. On permanent
disagreement the limiting mean square difference is $2V$
by (3). On finite agreement unequal values have probability
$o(p)$. This proves (4), also at zero variance.
