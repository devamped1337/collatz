---
name: theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_proof
desc: |
  Locate departures from tied counts by a joint estimate in
  date and count. Pack many such estimates using a rational
  recurrence with sparse errors.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_index|L15785]].
Use binary logs except for $\ln$ or an indicated base.
Write $\theta=\log 3$, $\lambda=\theta/2$, and
$\gamma=1-\lambda$. Write $\|y\|$ for distance to the nearest
integer. Sections 2 to 6 use the stated Subspace Theorem.
Section 7 is independent of it.

## 1. Last departure and base count

Take Haar $x$ and an integer shift $K$. For finite time $N$
this suffices for any shift $r$ in the binary integers, by
taking $K\equiv r\bmod 2^N$. Set
$$
 D_t=J_t(x+K)-J_t(x),\qquad Z_t=J_t(x)-t/2.
$$
Conditional on the first $t$ bits of $x$, each site at time
$t$ is affine in the unread bits with odd slope $3^{J_t}$
using its own count. Thus the next bit gives independent
fair letters over time in each row separately. Whether
$D_t$ moves is predictable and its change on a move is a
fresh fair sign. The drift of $|D_t|$ gives
$$
 a_j(z)=\Pr(D_j=0,D_{j+1}\ne0,Z_j=z),\qquad
 L_N(0,K)=\sum_{j<N,z}a_j(z).                              \tag{1}
$$
These facts also follow from
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, §1]].

For $l\ge1$ put $P_l(w)=l^{-1}(1+|w|/\sqrt l)^{-4}$. We claim
$$
 \Pr(Z_t=v,\ \|K3^{J_t(x)}2^{-t}\|\ge1/32)
 \ll\sum_{j<t,z}a_j(z)P_{t-j}(v-z).                         \tag{2}
$$

From absolute gap one, survival off zero for $u$ further
steps has probability $O((1+u)^{-1/2})$, uniformly given
the past. Stop the simple walk in move time at zero or
$m=\lceil\sqrt{u+1}\rceil$. Upper exit costs probability
$1/m$, and the mean visits per interior level are at most
two by gambler's ruin. At level $i>0$, holding at least $w$
steps requires equal sites modulo $2^w$ by the parity
bijection, obtained by reading one bit at a time. The
difference of the slopes has binary valuation
$v_2(3^i-1)\le2+v_2(i)$ by repeated squaring. Thus the
conditional mean time through the next move is at most
$4+v_2(i)$ by summing $\min(1,2^{2+v_2(i)-w})$.
The mean time to exit is $O(m)$. Apply Markov.

Given a prefix at $j$ where departure is due, take $l=t-j$.
No return through $t$ together with $Z_t-Z_j=w$ costs
$O(P_l(w))$. For $d=|w|/\sqrt l\le1$ require survival to
half time, then use the maximum binomial atom on the rest.
For $d>1$ partition the steps into blocks
$(\lfloor l/2^{i+1}\rfloor,\lfloor l/2^i\rfloor]$, $i\ge0$.
At least one has absolute centered count at least
$c|w|2^{-i/4}$ for a small fixed $c>0$. If $i=0$ use survival
to half time and the binomial point bound
$O(l^{-1/2}\exp(-c'd^2))$ there for the required increment.
For $i>0$ require survival only to the block start, costing
$O(2^{i/2}/\sqrt l)$ even for the first step. Next the
block tail costs at most $2\exp(-c'd^2 2^{i/2})$, and at
least half the bits are still fresh to supply the final
atom at cost $O(l^{-1/2})$. Summing proves the claim.
Thus $B_t(v)=\Pr(D_t\ne0,Z_t=v)$ satisfies the bound on
the right of (2), by the last departure.

Let $U_t(y)=T^t y-3^{J_t(y)}2^{-t}y$ denote the rational
offset. For next letters $e,f$ of $x+K,x$ respectively, put
$$
 V_t=\frac{U_t(x+K)-3^{D_t}U_t(x)}{1+3^{D_t}},\qquad
 V_{t+1}=\frac{3^e(1+3^{D_t})V_t+e-3^{D_{t+1}}f}
 {2(1+3^{D_{t+1}})} .
$$
The additive term is bounded by one and zero on a hold at
zero. The conditional mean square root of the multiplier is
at most $\kappa=(1+\sqrt3)/(2\sqrt2)<1$. On a hold this
is equality. On a move the choices are $3/(2+4w)$ and
$3/(6-4w)$ for $w=3^{D_t}/(1+3^{D_t})$. Use convexity of
their square roots in $w$.

Expand the bound for $\sqrt{|V_t|}$ from zero. For the
summand born at $u$, retain $|Z_u-v|\le(t-u)/2$ and drop
the final count condition. The later square root multipliers
cost at most $\kappa^{t-u-1}$ by conditioning successively.
Hence
$$
 \mathbb E[1_{Z_t=v}\sqrt{|V_t|}]
 \le\sum_{u<t}\kappa^{t-u-1}
 \sum_{|w-v|\le(t-u)/2}(B_u(w)+a_u(w)).
$$
This satisfies the same bound as $B_t(v)$. Indeed for
$h=t-u$, $j<u$, and these $w$, the triangle inequality
gives $P_{u-j}(w-z)\le(1+h)^5P_{t-j}(v-z)$, with at most
$h+1$ values of $w$. Also $1\ll(1+h)^3P_h(v-w)$ there.
The polynomial losses sum against $\kappa^{h-1}$.
At a tie $K3^{J_t(x)}2^{-t}+2V_t$ is an integer by binary
integrality and its dyadic denominator. Thus a tie in (2)
requires $|V_t|\ge1/64$, proving (2).

## 2. A bound on the ratio of scales

Take integers $s\asymp H$, $|v|=O(\sqrt H)$ with $H$ large.
Call a pair active if
$$
 \|(K+1/2)3^{s+v}4^{-s}\|\ge1/16.                           \tag{3}
$$
The half keeps the real center off every rational with
ternary denominator. Its scaled contribution is exponentially
small. At such a pair the left side of (2) for $t=2s$ is
$\gg H^{-1/2}$ by the central binomial point estimate.

Fix an active center $(s_0,v_0)$ and a block of $B$ consecutive
integer counts $v$ with lower middle $v_0$, $1\le B\le\sqrt H$.
Let $V$ be their union of closed unit cells. Set $A=100$,
$I=[s_0-AB/2,s_0+AB/2]$, $D=AB$. For $\xi\in\mathbb Z[1/3]$
use the data
$$
 \begin{aligned}
 R_\xi&=\min(M,v_2(\xi)/2),&
 b_\xi&=-\lambda v_3(\xi),&
 c_\xi&=\log_4(16|K+1/2-\xi|),\\
 F_3(s)&=\lambda(s+v),&
 F_\infty(s)&=\gamma s-\lambda v,&
 L_\xi&=\max(F_3^{-1}(b_\xi),F_\infty^{-1}(c_\xi)).
 \end{aligned}
$$
The integer cap $M$ exceeds the whole horizontal range.
Use $R_0=M,b_0=0$. At fixed $v$ the nonempty record
intervals $[L_\xi,R_\xi]$ are disjoint. A common point $s$
bounds the product of the three absolute values of the
difference by $4^{-s}4^{F_3(s)}4^{F_\infty(s)}/8<1$.
Only finitely many meet the rectangle, by denominator and
real bounds. No interval contains $s_0$ in its interior at
$v_0$, since $\xi3^{s_0+v_0}4^{-s_0}$ would be integral
within strictly less than $1/16$ of the tested number.
The left endpoints are $4$-Lipschitz in $v$. Thus the
lengths $d_\xi$ clipped to $I$ are at most $3D/5$ on $V$.

Write $M_v(t)=D-\sum_\xi(d_\xi-t)_+$. For $1\le t\le D$
and every $\epsilon>0$ we show
$$
 |\partial_v\ln M_v(t)|\le4/t\quad\text{a.e.},\qquad
 \int_V M_v(t)^{-1}\,dv\ll_\epsilon(D/t)^\epsilon .          \tag{4}
$$
The derivative follows since each length above $t$
contributes $t$ to $M_v(t)$.

Fix constants $A_1,P>1$ and $\rho>0$. At scale $u$ consider
a list in order of $m\ge2$ records of clipped lengths at
least $u/P$ with $L_m-R_1\le A_1u$. Use original endpoints
for all slacks $d_{i,j}=F_j(L_i)-b_{i,j}$, where
$b_{i,3}=b_i$ and $b_{i,\infty}=c_i$. Put
$G=\sum_{i<m}(L_{i+1}-R_i)$. Uniformly for large $u$,
$$
 \sum_{j=3,\infty}\left(\sum_i d_{i,j}
 -\max_i\{d_{i,j}-F_j(L_i)+F_j(L_1)\}\right)\le G+\rho u.
                                                               \tag{5}
$$
Use the vector $(\xi_i-\xi_1)_{i>1}$. At each place
take as forms the differences from the record minimizing
the corresponding coordinate in $(-R_i,b_i,c_i)$. These
are fixed rational bases once $m$ and the indices are fixed.
The base-four log of the absolute product is bounded above
by the sum of the coordinates less the three minima, using
the factor $16$ at infinity. This equals $G$ minus the
left side of (5) since $F_3+F_\infty$ is the identity.
Multiply the vector by $2^{-2R_1}3^{\max b_i/\lambda}$.
It becomes integral without changing the product, with norm
at most $4^{L_m-R_1}$ by bounding each of the last two
coordinates by $F_j(L_m)$. Use the product formula if $m=2$.
Otherwise $m\le A_1P+2$, so failure along $u\to\infty$ gives
a fixed rational relation on a subsequence by the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with exponent $\rho/(2A_1)$. The coefficients on records
sum to zero. The first nonzero coefficient occurs before
the last record. Its term has uniquely smallest binary
valuation eventually, since consecutive $R_i$ differ by
at least $u/P$ and only the last record can be capped or equal to zero. This proves (5).

Set $U=M_v(u)/u$, and let $f_v(u)$ be the number of
lengths above $u$ divided by $U$. It is the logarithmic
derivative of $M_v$ in $u$ almost everywhere, in $[0,1]$.
Choose small $\delta>0$, then large integers $Q,P$ in order.
Use $A_1=10/\delta$, $\rho=1/(2Q)$. Consider scales above
the fixed threshold of (5), below $\min(B,\delta D/4)$,
with $f_v(u)>\delta$ and $M_v(u/P)\le Q^{-2}M_v(u)$.
At least $\delta U/4$ records of length above $u$ have
total slack below $u/Q$ each. To see this, one long
record alone is impossible since $M_v(u)\ge2D/5$ then.
Pair consecutive long records. There are at least
$\delta U/2$ pairs. At most $U/A_1$ have intervening
distance above $A_1u$, since the distances sum to at most
$M_v(u)$. In each closer pair insert all intermediate
records of clipped length at least $u/P$. The left side
of (5) pays at least $\sum_j\min(d_{m,j},u/5)$ from the
last member, since $L_m-L_1\ge u$. Thus a last record with total slack
at least $u/Q$ costs $u/(2Q)$ in gaps. These gaps over
all pairs total at most $M_v(u/P)$, even including omitted
short records. At most $2U/Q$ pairs pay, as required.

Call the event of having these many long records of small
slack $E_u$. In each subinterval of $V$ of length $u$ at
most $O(\min U)$ records are long somewhere. Indeed $U$
is comparable throughout by (4)'s derivative bound. Each
such length exceeds $u/2$ over a fixed fraction by the
Lipschitz bound, and at most $2U$ exceed $u/2$ at a point.
Small slack forces $v$ within $O(u/Q)$ of
$b_i/\lambda-b_i-c_i$ since $L_i-b_i-c_i$ is the total
slack. Hence only $O_\delta(1)$ of the $Q$ equal children
meet $E_u$, by counting incidences.

Finally $\ln(D/M_v(t))=\int_t^D f_v(u)\,du/u$. Removing
the fixed end ranges costs $O_{\delta,Q,P}(1)$, and
$f_v\le\delta$ costs at most $\delta\ln(D/t)$. Scales
where $M_v(u/P)>Q^{-2}M_v(u)$ cost at most $2\ln Q$ per
range $[tP^i,tP^{i+1}]$, by monotonicity up to their
supremum. For the rest integrate $1_{E_u}$. Use scales
$u=u_0Q^{-z-i}$ down from the upper cutoff $u_0$ to the
larger of $t$ and the fixed lower threshold, with $i\ge0$
and $z$ uniform in $[0,1]$. This last integral is $\ln Q$
times the average number of such events. For each $z$
cover $V$ by intervals inside it of the first length, with
one overlapping end piece if needed. Subdivide successively,
multiplying weights by $Q$ on children meeting the event
and one elsewhere. Integrated weight grows by a factor at
most $1+C_\delta$ per level. By Jensen in $z$ the mean
exponential of the integral is bounded by
$2(1+C_\delta)^{1+\ln(D/t)/\ln Q}$. Choose $\delta$,
$\ln(1+C_\delta)/\ln Q$, and $2\ln Q/\ln P$ each below
$\epsilon/3$. Since $|V|=D/A$, this proves (4).

## 3. Distributing the active pairs

Starting as in §2 with block size $W\le\sqrt H$, construct
a probability measure $\mu$ on active pairs within the block
and $|s-s_0|\le AW$ such that for every integer $v$ and real
interval $J$ of length $l\ge1$,
$$
 \mu\{(s,v):s\in J\}\ll W^{-1}\min(1,(l/W)^{2/3}).           \tag{6}
$$

At a node of size $B$ use $I,V$ as above. Each integer
$v$ has an active $s$ in $I$. Indeed on an inactive run
the nearest integers in (3) satisfy $4m_{s+1}=3m_s$ by
rounding, so $\xi=m_s4^s/3^{s+v}$ is constant and its
record contains the run. A run through $I$ contradicts
$d_\xi\le3D/5$.

For a large integer $q\le B$ split the counts deterministically
into $q$ consecutive blocks as equal as possible, independently
of the horizontal center. Put $t=10D/q$. At a child's middle
integer ask for $\lceil q^{3/4}\rceil$ active positions in
$I$ separated by at least $t$. On failure, intervals of
radius $t$ around a maximal separated set cover all active
positions. The complement has $O(q^{3/4})$ pieces, each
covered except for at most two units by one record. Hence
$M_v(t)\ll q^{3/4}t$, since even counting a separate cost
$t$ for every piece suffices. By (4) this holds on the
child's whole vertical interval. Each failure contributes
$\gg q^{-3/4}$ to the integral by width at least $B/(2q)$.
Thus there are $O(q^{13/16})$ failures by (4) with
$\epsilon=1/16$.

At level $i\ge1$ take $q_i=(q_*+i)^8$ for large fixed $q_*$.
If $B<q_i$ choose $v$ uniformly from this node and one
active position there, and stop. Otherwise discard failed
children, choose among the rest proportionally to sizes,
and choose uniformly among the indicated number of separated
centers. For a given vertical child the new horizontal
intervals of radius $AB_{\rm child}$ are disjoint inside
the parent's interval of radius $AB$ since
$B_{\rm child}\le2B/q_i$. The losses in vertical length
are at most $Cq_i^{-3/16}$ proportionally, summable and
less than half each. All normalization factors together
are bounded.

For fixed $v$ the block sizes $B_d$ on surviving branches
at depth $d$ are predetermined, with
$|B_d-W/\Pi_d|\le2$, $\Pi_d=\prod_{i\le d}q_i$. A single
node contributes at most $C W^{-1}\Pi_d^{-3/4}$ to that
$v$, by telescoping sizes down to the final uniform choice
and summing subsequent horizontal probabilities. For
$1\le l\le W$ take the last available $d$ with $B_d\ge l$.
At most two nodes there meet $J$ for this $v$. By the next
split or the stopping rule, $B_d\le2q_{d+1}l$. Therefore
$$
 \Pi_d^{-3/4}\ll(l/W)^{2/3}q_{d+1}^{2/3}\Pi_d^{-1/12}
 \ll(l/W)^{2/3}.
$$
The final factor is bounded by polynomial growth of $q_i$
and at least geometric growth of $\Pi_d$. This proves (6),
including the marginal bound at depth zero.

## 4. Adding separated dates

Take $W=\lfloor\sqrt H\rfloor$. One active pair with
$s_*\asymp H$, $|v_*|=O(W)$, $2s_*+2AW\le N$ forces
$L_N(0,K)\gg\sqrt W$. More generally, take $m$ such pairs
with the same bounds. Suppose there is a real $S$ and one
scale $X$ per pair such that
$$
 X\ge1000W,\qquad X\le S-s_*\le8X,
$$
the scales increasing by factors at least $32$. Then
$$
                    L_N(0,K)\gg m\sqrt W.                    \tag{7}
$$
The constants depend only on the comparison bounds for
$s_*,v_*$. In particular a bound $O(H^{1/4})$ on the
left permits only boundedly many such scales.

Indeed integrate (2) at $t=2s$ against the sum of the
measures in (6). The left side is $\gg m/W$. For fixed
$j,z$ and one measure, the shell $R\le2s-j<2R$ costs
$$
 \int_{\rm shell}P_{2s-j}(v-z)\,d\mu
 \ll\frac1{W\sqrt R}\min(1,(R/W)^{2/3}).
$$
Use (6) over length $R$ and sum
$(1+|v-z|/\sqrt{2R})^{-4}$ over integers at cost $O(\sqrt R)$.
Dyadic summation gives $O(W^{-3/2})$. Use this bound for
the earliest rectangle meeting $2s>j$. Every later rectangle
has $2s-j\gg X$ throughout, since the previous center is
at least $32X$ below $S$ and the present one at most $8X$
below. The shell sum there costs $O(1/(W\sqrt X))$. These
costs sum geometrically to $O(W^{-3/2})$ too. Apply (1).

We will also need the behavior just after the first differing
letter. For any nonzero binary integer $r$ of valuation $d$
and integers $1\le h\le\sqrt d$,
$$
                    L_{d+h}(0,r)\asymp\sqrt h .              \tag{8}
$$
The first $d$ letters agree and the next differs, by the
parity bijection. The martingale variance bound gives the
upper estimate and monotonicity suffices for bounded $h$.
Take a lift modulo $2^{d+h}$ and $s_*=\lfloor d/2\rfloor+1$.
For large $d$, every integer $|v_*|\le\sqrt d$ is active
there. Before the half perturbation the distance is $1/4$
for even $d$ and $1/2$ for odd $d$. Tile these integers by
complete blocks of size $B=\lfloor h/300\rfloor$, dropping
any remainder. Average the measures of §3 at these centers
with initial size $B$ and $H=d$. The largest date is at
most $d+2+2AB\le d+h$. In (6) the prefactor becomes
$O(d^{-1/2})$ and the horizontal scale $B$. The shell sum
is $O((dB)^{-1/2})$ against a left side $\gg d^{-1/2}$.
This proves (8).

## 5. Any positive slack

By Haar invariance $L_N(gh^{-1})$ is a right-invariant
pseudometric on the affine group. Indeed it is the mean
absolute difference of the two adjusted counts on one
Haar input. Symmetry includes changing the sign of a
translation. The drift calculation also holds at nonzero
initial degree. The signed mean gives $L_N(a,r)\ge |a|$.
By the triangle inequality,
$$
 L_N(0,r)\le L_N(a,r)+|a| L_\infty(1,0).
$$
The generator has finite length by
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]].
Its upper estimate over $E_{R^2}(5)$ at degree zero gives
$L_\infty(0,\eta)\ll\sqrt{1+H_\eta}$ for translations of
reduced height $H_\eta$. Take $R^2=1+H_\eta$ and use
$5\gamma>1$. Bounded heights give only finitely many shifts.

It suffices to prove (a) for translations of height $H$,
since a dominating degree settles the other case. Use
$N=\lceil H+u\rceil$ and a lift $K$ modulo $2^N$.
For bounded $u$, the first differing letter occurs by
$\lfloor H\rfloor+1$. For large $u$ and small fixed
$\epsilon<1/20$ there exists an integer $s$ with
$$
 s_1=\lceil\epsilon u\rceil\le s\le
 s_2=\lfloor H/2+u/4\rfloor,\qquad \|K(3/4)^s\|\ge1/8 .
$$
Otherwise the nearest integers obey $4m_{s+1}=3m_s$
throughout. The constant $\eta=K-m_s(4/3)^s$ has
$H_\eta\le2s_1$ by its denominator and approximation at
$s_1$. Thus $\eta\ne r$. Clearing denominators and then
using the congruence at $s_2$ gives
$$
  2s_2\le v_2(r-\eta)\le H+2s_1+1,
$$
impossible.

Take the first such $s$ and $\delta=(10A)^{-2}$. If
$s\le\delta u^2$ use (7) with scale parameter $s$ and
$v_*=0$. The half perturbation is negligible and
$2s+2A\sqrt s\le H+u/2+u/5$. This yields $\gg u^{1/4}$.
Otherwise take $\eta$ from the preceding run ending at
$s-1$. Now $\delta u^2\le 2s-2\le d=v_2(r-\eta)\le H+2s_1+1$.
Set $h=\lfloor\sqrt\delta\,u/2\rfloor$. Then $h\le\sqrt d$,
$d+h\le N$. By (8),
$$
 L_N(0,r)\ge L_{d+h}(0,r-\eta)-L_\infty(0,\eta)
 \ge c\sqrt h-C\sqrt{1+2s_1}.
$$
The constants here do not depend on $\epsilon$. Choosing
it sufficiently small gives $\gg\sqrt u$. This proves (a),
including the longer deadline by taking $u=\lfloor H\rfloor$.

For $r_m=(4/3)^m$ and $m\ge1$, (8), monotonicity, and the
[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_index|balanced upper bound of L15407]]
give $L_{2m+h}(0,r_m)\asymp\min(\sqrt h,m^{1/4})$ for
all integers $h\ge1$. For any integer $u\ge1$ take
$m=\lceil u/\theta\rceil$ and arbitrarily large $D$
divisible by $2\cdot3^{m-1}$. Then $k=r_m(2^D-1)$ is
a positive integer by Euler's theorem and
$\lceil\log k+u\rceil\le D+2m$. Through that deadline
$k$ has the parity effect of $-r_m$, by congruence modulo
$2^{D+2m}$. This gives the asserted upper examples.

## 6. Localization of low cost

Let $a=0$, $z>0$ by symmetry,
$\Delta=|\log z-2b|$, $W=\lfloor\sqrt H\rfloor$ and
$N=\lceil5H\rceil$. Take a lift $K$ modulo $2^N$.
Use scales $X=1000W\cdot32^i$, $i\ge0$, up to $\Delta/100$.
The bound of (a) covers bounded $\Delta/W$. As this ratio
grows, we find an active center at $v_*=0$ at every scale.

If $\log z>2b$ put $S=\log_{4/3}r=b+\Delta/(2\gamma)$.
For $X\le S-s\le2X$ we have $s\ge b$, $s\asymp H$, and
$2s+2AW\le5H$ for large $H$ since $2S\le H/\gamma$.
By clearing denominators $K(3/4)^s$ equals $(4/3)^{S-s}$
modulo one. Let $m_s$ be a nearest integer to
$(4/3)^{S-s}$. If all distances are below $1/8$, then
$|4m_{s+1}-3m_s|<7/8$, so $4m_{s+1}=3m_s$. The first
$m_s$ would be a positive multiple of $4^{X-2}$,
exceeding its upper bound $(4/3)^{2X}+1$.

Otherwise set $S=b$, $s=b-i$ with $X\le i\le8X$.
Here $b\asymp H$, $s\asymp H$, $3\nmid z$. Choose
$A_0\equiv-z4^{-b}\bmod 3^b$. Reducing $(3^bK-z)/4^s$
modulo $3^i$ gives
$$
 K(3/4)^s\equiv z4^{-s}3^{-i}+A_0(4/3)^i\pmod1 .             \tag{9}
$$
The first term has size $2^{-\Delta+2\gamma i}=o(1)$.
If all second terms have distance below $1/8$, their
centered numerator residues $e_i$ modulo $3^i$ obey
$e_{i+1}=4e_i$, since the difference is divisible by $3^i$
and smaller in magnitude. But $e_X\ne0$, so
$|e_{8X}|\ge4^{7X}>3^{8X}$.

Either contradiction supplies (3) with room for the half
perturbation. Summing by (7) proves (b).

## 7. An elementary restriction on sparse errors

We prove (c) in a form allowing variable spacing. Take
$1\le W<N$, $N/W\to\infty$, $L=\ln(N/W)$. Allow the
denominator of $x_0$ to be at most $\exp(N/L^2)$.
Suppose the support of $a_1,\ldots,a_N$ fits in $f$
intervals of diameter $W$ with $f\le L/(24\ln L)$.
Write $r=p/q$, $l=\lceil L\rceil$, and $Q=l^4$.

### A polynomial with few terms

Choose one support position from each nonempty interval.
By pigeonholing the fractional parts of multiples of the
vector of these positions scaled by $l^2/N$ in boxes of
side $1/Q$, take $l^2\le m\le l^2Q^f$ with $mi/N$
within $1/Q$ of an integer at each representative.
For empty support take $m=l^2$. Thus $m\le(N/W)^{1/3}$
eventually. Set $d=\lfloor N/m\rfloor$, $B=\lceil3d/Q\rceil$.
For every nonzero position $i$ we have
$$
 |i-dj_i|\le N/(mQ)+W+m\le B,\qquad 0\le j_i\le m
$$
for the integer of its representative, since
$W+m=o(d/Q)$. As $2B<d$, labels are unique and nondecreasing.

Put $D=(pq)^B$, $t=r^d$, $y=-pD x_0$, and
$$
 S(X)=D\sum_{a_i\ne0}a_i r^{i-dj_i}X^{j_i}.
$$
It is integral with degree at most $m$, at most $f$ nonzero
terms, and coefficient magnitudes $\le\exp(\beta)$ where
$\beta=O(d/L^4+\ln N)$ since $|a_i|\le p+q$. The absolute numerator
and denominator of $y$ have logarithms $O(md/L^2+d/L^4)$.
By telescoping,
$$
 S(t)-y=pD r^N x_N,\qquad |S(t)-y|\le pD t^m.                \tag{10}
$$
Every truncation through a degree $j\ge0$ differs from $y$
at $t$. Indeed the included positions form a prefix even
when a grouped coefficient cancels. The difference is
$pD r^i x_i\ne0$ at its last included position, or $i=0$
for an empty prefix.

### Finding a common factor

Set $\alpha=\log_q(q/p)$, $T=\lfloor\alpha m/8\rfloor$,
$K=\lceil8/\alpha\rceil$. For integers
$\lfloor m/2\rfloor\le M\le m$, $l\le b\le2l$, consider
the rational vector space
$$
 V_{M,b}=\{P\in\mathbb Q[X,Y]:\deg_X P\le T,\quad
 \deg_Y P<b,\ X^M\mid P(X,S(X))\}.
$$
Write $U_{M,b}$ for its span over $F=\mathbb Q(X)$ in
$F[Y]$. Every member of $V_{M,b}$ satisfies
$$
                         P(t,y)=0 .                          \tag{11}
$$
Indeed the $M$ equations have integer entries of size
$\exp(O(l(\beta+\ln N)))$ by expansion. Using a maximal
nonzero minor, Cramer's rule gives an integral basis over
the rationals with log coefficient cost
$O(ml(\beta+\ln N))=o(md)$, since $d\gg N^{2/3}$.
For these basis members substitution preserves this bound.
Thus $|P(t,S(t))|\le\exp(o(md))t^M$. Changing $S(t)$ to
$y$ costs at most $\exp(o(md))t^m$ by (10) and
$|S(t)|,|y|\le2pD$. Clearing denominators gives lower bound
$q^{-dT}\exp(-o(md))$ for any nonzero value at $(t,y)$,
impossible since $\alpha M\ge\alpha(m-1)/2$.

For $j=\dim_F U_{M,b}$ we have
$j(T+1)\ge\dim_{\mathbb Q} V_{M,b}\ge b(T+1)-M$ by
projection to $j$ suitable coefficients in $Y$. Moreover
$1\notin U_{M,b}$. Fix $j$ columns supporting a nonzero
minor of $j$ members of $V_{M,b}$, and minimize its order at
$X=t$ over such choices of rows. If the full rows there
are dependent, a nontrivial rational combination vanishes
there identically in $Y$. Divide that combination by $X-t$.
It still belongs to $V_{M,b}$ as $t\ne0$, and replacing
a row of nonzero coefficient lowers the chosen order.
Hence some minor survives at $t$. A representation of one
would then have coordinates regular there by solving on
this minor, contradicting (11). Consequently
$$
                    1\le b-j\le K .
$$

Use $K+1$ levels $M_i=\lfloor m/2+im/(2K)\rfloor$,
$0\le i\le K$. For each, the codimension $b-j$ cannot
increase with $b$, since $U_{M,b}+Y U_{M,b}\subset U_{M,b+1}$
and multiplication raises the largest degree. At most
$(K+1)(K-1)$ steps have a drop for some level. Choose
$b\in[l,2l)$ without any drop to $b+1$. By nesting,
two successive levels $M_-<M_+$ give the same space $U$
there, and $\dim(U+YU)=\dim U+1$.

Take a nonzero member $P_0$ of least degree in $U$.
The extra direction in $U+YU$ is the shift of a member
of largest degree. Hence every member of smaller degree
has its shift in $U$. The shifts of $P_0$ through that
largest degree span $U$ by elimination. Thus
$1\le\deg_Y P_0\le K$. Choose a positive-degree irreducible
factor over $F$, taking a primitive representative $Q_0$
over $\mathbb Q[X]$. Write $k=\deg_Y Q_0$, $\delta=\deg_X Q_0$.
By Gauss's lemma $Q_0$ divides every member of $V_{M_+,b}$
in $\mathbb Q[X,Y]$. The quotients have $X$-degree at most
$T-\delta$, so $b(T+1)-M_+\le b(T-\delta+1)$ and
$\delta\le m/l$. Also
$$
 u=\operatorname{ord}_0 Q_0(X,S(X))\ge M_+-M_-\ge m/(3K).
                                                               \tag{12}
$$
Indeed the least multiplicity of this factor among nonzero
members equals that in the span over $F$, the same at both
levels. If (12) failed, dividing one member of least
multiplicity at the higher level by $Q_0$ would lower that
multiplicity while retaining the lower level. The zero
polynomial has infinite order.

### Eliminating the sparse exponents

Set $\Theta=X\,d/dX$, $R=\partial_Y Q_0$, and
$\mathcal D=XR\partial_X-X(\partial_X Q_0)\partial_Y$.
Writing brackets for substitution of $S$,
$$
 R[S]\Theta B[S]-(\mathcal DB)[S]=(\partial_Y B)[S]\Theta Q_0[S]
 \equiv0\pmod{X^u}.
$$
Use equality for infinite $u$. List the exponents of $S$
as $i_1,\ldots,i_g$, $g\le f$. From $B_0=Y$ recurse by
$$
 B_{j+1}=R\mathcal DB_j-(2j\mathcal DR+i_{j+1}R^2)B_j .
$$
The product rule gives by induction
$$
 B_j[S]\equiv R[S]^{2j}\prod_{a=1}^j(\Theta-i_a)S
                 \pmod{X^u}.
$$
No division by $R[S]$ occurs. Thus $B_g[S]$ has order
at least $u$. Its defining polynomial $B_g$ has degrees
at most $2g\delta$ and $1+2g(k-1)$ in $X,Y$ respectively.
If $B_g\ne0$, the resultant of $Q_0,B_g$ in $Y$ has
degree at most $(1+4gk)\delta=o(m)$, yet order at least
$u$ by its polynomial Bézout identity. Thus it vanishes.
In every case $Q_0$ divides $B_g$ over $F$.

At any root $w$ of $Q_0$ over an algebraic closure of $F$,
$R(X,w)\ne0$ by separability. The same differentiation
now holds exactly with $w$ for $S$ and gives
$\prod_a(\Theta-i_a)w=0$. For $g=0$ this gives $w=0$.
Otherwise interpolate on the distinct $i_a$ to decompose
$w$ into eigenvectors of $\Theta$ with these eigenvalues.
Dividing each by the corresponding $X^{i_a}$ gives a
constant algebraic over $\mathbb Q$. Indeed differentiating
the monic minimal polynomial of a constant gives a relation
of lower degree, so all coefficient derivatives vanish.
Every root is therefore polynomial of degree at most
$\delta$, since at higher degree the leading $Y$ term
would dominate at infinity.

Factor $Q_0$ using these polynomial roots. Its leading
coefficient has order at most $\delta$, so some root agrees
with $S$ to order at least $(u-\delta)/k\ge m/(4K^2)$,
or equals it at infinite order. As $\delta<m/(4K^2)$
eventually, this root is the truncation through degree
$\delta$. By (10) and the coefficient bounds, that
truncation at $t$ differs from $y$ by at most
$\exp(o(md))t^{m/(4K^2)}$. But the difference is nonzero
with denominator at most $q^{d\delta}\exp(o(md))=\exp(o(md))$.
This contradiction proves (c).

## 8. Many dates below the denominator threshold

In (9) take $\Delta=2b-\log z>0$ and $R=\Delta/\sqrt H$
tending to infinity. Here $b\asymp H$. Let $x_i$ be the
centered fractional part of $A_0(4/3)^i$ for $i\ge1$.
It has denominator $3^i$, and $3x_{i+1}-4x_i$ is integral.
Use blocks $[j,(1+C)j]$ starting at
$j=\lceil\sqrt H R^{1/4}\rceil$, multiplying $j$ by
$2(1+C)$ each time, where $C=\lceil(\ln R)^3\rceil$.
Stop before exceeding $\sqrt H R^{3/4}$. There are
$\gg\ln R/\ln\ln R$ blocks. Throughout $i=o(\Delta)$
and $i=o(H)$, so $s=b-i\asymp H$, and the first term
in (9) is uniformly $o(1)$.

Use §7 with $p=3,q=4$, initial value $x_j$, length $N'=Cj$
and $W'=\sqrt H R^{1/8}$. We have $\ln(N'/W')\asymp\ln R$
and $j\ln3\le N'/\ln^2(N'/W')$. Each nonzero error touches
a value of absolute size at least $1/7$. A maximal subset
of such indices with separation $W'/4$ covers all errors
by intervals of radius $W'/4+1$, hence diameter at most
$W'$. Thus each block gives $\gg\ln R/\ln\ln R$ separated
indices. Between blocks separation is larger. By (9) the
resulting pairs $(s,0)$ satisfy (3).

Keep $m\asymp(\ln R/\ln\ln R)^2$ of them. All rectangles
of §4 fit before $\lceil5H\rceil$. In the proof of (7),
for a given departure keep the full shell bound for the
nearest center. For the others any positive lag is
$\gg W'$ since $W'/\sqrt H\to\infty$. Their total cost
is $O(m/(W\sqrt{W'}))=o(W^{-3/2})$ for $W=\lfloor\sqrt H\rfloor$.
This proves (d), including the fixed power margin.
