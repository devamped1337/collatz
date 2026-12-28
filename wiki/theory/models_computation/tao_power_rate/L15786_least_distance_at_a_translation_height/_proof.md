---
name: theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_proof
desc: |
  A product over three places bounds the length outside
  long intervals of approximation. A random count converts
  this length to time away from ties. Cutting the uncovered
  length at the deadline gives the finite-date transition.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_index|L15786]].
We use sections 1, 2, 4 and 6 of the
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|proof of L15406]],
the activity and separation estimates in
[[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_proof|the proof of L15785]]
and the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
By Haar invariance we may take $r>0$.

## 1. A conditional upper bound

Write $J_j=J_j(U)$, $D_j=J_j(U+r)-J_j$. A move is a
step at which $D$ changes. Given the prefix, each site
is affine of odd slope in the unread bits. Whether to
move is known before reading the next bit. One fair bit
then gives either a move sign or a common parity. The
move signs form a simple symmetric walk $S$ independent
of the stream of bits used for holds. After exposing the
hold stream, the number of moves up to a fixed date is
a stopping time for $S$. The drift of $|D|$ equals the
indicator of moving from zero, called a departure.
In particular $F_j$ is nondecreasing.

For any rational shift $I\in\mathbb Z[1/3]$,
$$
 F_j(I)\le \sqrt{j/\pi}+o(\sqrt j)\qquad(j\to\infty)
 \tag{1}
$$
uniformly. Indeed (11) of L15406 with $R=\sqrt j$
bounds the moves by $(1/2+\epsilon)j$ except with
probability $o(1)$ for each fixed $\epsilon>0$.
The comparison there counts all steps except holds at
zero. Stop at the rounded cap if earlier, at mean cost
$o(\sqrt j)$ by the second moment bound $j$. Optional
sampling bounds the capped mean by the ordinary walk
mean at the cap. Use $\mathbb E|S_k|=\sqrt{2k/\pi}+O(1)$
and let $\epsilon$ decrease to zero.
The same upper bound holds for $F(I)$ whenever
$|I|\le2^{\gamma j}$ and $3^{\lfloor j/2\rfloor}I$
is integral, by (16) of L15406 with $t_0=1$, degree zero.
These bounds are $O(\sqrt{1+j})$ including bounded $j$.

Suppose $|x_H|\le B$ with $B$ fixed. Then
$\log z=H$ for large $H$. Put $m'=z/2^d$. The first
$d$ letters agree, $P=J_d$ is binomial with parameters
$d,1/2$, and conditional on this prefix the remaining
translation is $I=m'3^{P-b}$ with fresh Haar base. Put
$$
 \begin{aligned}
 j_P&=\left\lceil\max\left(0,2(b-P),
           \frac{\log m'+\theta(P-b)}{\gamma}\right)\right\rceil\\
    &= H-d+W\psi((P-d/2)/W-x_H)+O(1).
 \end{aligned}
$$
This puts $I$ in the stated box. For $t\ge0$ integral
or infinite, the conditional estimate is
$$
 \begin{aligned}
 F_{d+t}(r)&=\mathbb E_P F_t(I),\\
 F_t(I)&\le \sqrt{k/\pi}+o(\sqrt k),\qquad
            k=\min(t,j_P)\to\infty,\\
 F_t(I)&\ll\sqrt{1+j_P}.
 \end{aligned} \tag{2}
$$
The last line is $O(\sqrt{1+W+|P-d/2|})$ for bounded
$(H-d)/W$. If $(H-d)/W\to t_0$ finite and $x_H\to x$,
then $(P-d/2)/W$ converges in law to $Z$. The normalized
upper bounds have bounded second moments. Thus
$$
 \limsup F(r)/\sqrt W\le h_{t_0}(x). \tag{3}
$$
At a deadline $j$ with $(j-H)/W\to u\in[0,\infty]$
and $t_0=0$, the same reasoning replaces $\psi$ by
$\min(u,\psi)$ inside $h_0$. If $j<d$ use zero.

## 2. Intervals of approximation

Keep $|x_H|\le B$, fix $A>1$, $M\ge40(1+A+B)$,
and take $p$ even within two of $H-MW$ and $n$ integral
within two of $H+MW$. Take a positive integer
$K\equiv r\bmod 2^{\lceil4H\rceil}$ and $K'=K+1/2$.
The lift preserves the words through $n$, regardless
of its real size. For $|v|\le AW$ define
$$
 B_v(t)=\theta(t/2+v),\qquad C_v(t)=t-B_v(t).
$$
A record $\xi_i\in\mathbb Z[1/3]$ gives the interval
$[L_i(v),R_i]$ where
$$
 \begin{aligned}
 R_i&=\min(\lfloor3H\rfloor,v_2(\xi_i)),\\
 B_i&=-\theta v_3(\xi_i),\qquad C_i=\log(64|K'-\xi_i|),\\
 L_i(v)&=\max\big(B_v^{-1}(B_i),C_v^{-1}(C_i)\big).
 \end{aligned}
$$
At zero use $B_i=0$ and the cap for $R_i$. The denominator
and real bounds leave only finitely many records meeting
a compact rectangle. Distinct closed intervals are disjoint.
At a common point $t$, the product of the absolute values
of the difference at two, three and infinity would be at
most $2^{-t+B_v(t)+C_v(t)}2/64<1$, impossible since the
difference has denominator a power of three.

The final record $\xi_f=K-r$ has $B_f=\theta b$,
$C_f=\log(64(r+1/2))$ and capped $R_f$. It starts at
$$
 T(v)=H+W\psi(v/W-x_H)+O(1),\quad B_f+C_f=H+O(1).
 \tag{4}
$$
Here and below $T(v)$ in the interval argument denotes
$L_f(v)$. It lies strictly between $p$ and $n$.
Clip earlier records to $[p,T(v)]$. For fixed $\delta>0$
retain those of clipped length at least $\delta W$.
Write $G_\delta(v)$ for the length left uncovered there.
Uniformly,
$$
 G_\delta(v)\ge T(v)-H-o(W). \tag{5}
$$

To prove this, number the retained records in order,
appending $f$. With no earlier record the bound follows
from $p\le H$. Otherwise put $l_i=\max(p,L_i)$ for $i<f$.
On the vector of differences from the first record take
the coordinate forms at infinity and three, and differences
from the last record at two. Each is a rational basis.
At two the product has binary log at most $-\sum_{i<f}R_i$.
At infinity and three together each term $1<i<f$ costs at
most $C_v(l_i)+B_v(l_i)=l_i$. For the last, the cost is
$$
 \max(B_f,B_1)+\max(C_f,C_1)\le B_f+C_f+l_1-p.
$$
Indeed $B_v(p)\le B_f$ and $C_v(p)\le C_f$ by the size
of $M$. The increments to $l_1$ sum to $l_1-p$.
Thus the log product is at most
$G_\delta(v)-(T(v)-H)+O(1)$.

Here is the arithmetic argument also used below.
Multiplication by $2^{-R_1}3^{\max_i B_i/\theta}$
makes the vector integral, with unchanged product and
sup norm at most $2^{L_f-R_1}$. This follows by bounding
both final coordinates at $L_f$, and also works for a
list with any last record in place of $f$. A deficit
of $\epsilon W$ in (5) gives an exponentially small
product with norm at most $2^{O_M(W)}$. The dimension
is bounded for fixed $\delta,M$. Pass to a fixed list
length. In dimension one the product formula suffices.
Otherwise the Subspace Theorem at infinity, two and three
with a sufficiently small fixed positive exponent gives
a fixed rational relation on a subsequence. Its coefficients
on the records sum to zero. The first nonzero coefficient
precedes the last record. It gives a uniquely lowest
binary valuation since earlier $R_i$ are uncapped, their
successive gaps are at least $\delta W$, and $R_f$
is much later. This contradiction proves (5).

## 3. Activity inside a cell

We need many dates with appreciable distance from an
integer on the actual count path. We first prove the
geometric estimate that supplies them. Lengths in this
step are real until the rounding argument.

Replace $B_v(t)$ by $P(t)+v$ where $P$ is continuous
piecewise linear with slopes in $[0.7,0.9]$, and keep
$C_v(t)=t-B_v(t)$. The disjointness and arithmetic
argument above still apply. Call a point free if it
is outside all open record intervals. At a free point
$(x,v_0)$ take $I$ of length $D/2$ centered at $x$
and $V$ of length $\lambda D$ centered at $v_0$,
$\lambda=10^{-3}$. We work below the cap. For $v\in V$
write $\ell_i(v)$ for lengths clipped to $I$ and put
$$
 M_v(s)=|I|-\sum_i(\ell_i(v)-s)_+.
$$
At $v_0$ no record covers more than half of $I$. Left
endpoints are 10-Lipschitz in $v$, right endpoints fixed,
so no clipped length exceeds $7|I|/8$ throughout $V$.
For every fixed $\eta>0$ we have
$$
 \int_V\frac{dv}{M_v(s)}\ll_\eta(D/s)^\eta,\qquad
 |\partial_v\ln M_v(s)|\le10/s\quad\text{a.e.}
 \quad(1\le s\le D/4). \tag{6}
$$
Indeed each length above $s$ pays $s$ into $M_v(s)$,
which proves the derivative bound.

For the integral take a scale $z$, large compared with
fixed constants $K_0,C_0,J>20$ below. Pair successive
records of clipped length greater than $z$ with distance
between them at most $C_0 z$. Insert all intervening
records of length at least $z/K_0$. The sum of the
internal gaps of this list is at least $z/(2J)$ if
the last record has slack
$L_i-B_i-C_i\ge z/J$. To see this use the same bases
as in (5). On all records after the first the cost at
infinity and three together is at most the sum of their
left endpoints. On the last record it saves at least
$z/J$. Indeed the two nonnegative slacks
$B_v(L_i)-B_i,C_v(L_i)-C_i$ sum to its slack, one
vanishes, and both coordinates grew by at least $z/10$
since the first left endpoint. The cost at two subtracts
all right endpoints except the last. Clipping preserves
internal gaps. Thus a violation saves $z/(2J)$ in the
log product. The scaled norm is at most $2^{C_0z}$,
the dimension is bounded and the valuations are separated
by $z/K_0$. The contradiction of section 2 applies
uniformly, including for moving graphs and cells.

Write $U=M_v(z)/z$ locally and
$f(v,z)=\#\{\ell_i>z\}/U\le1$. Fix $0<\rho<1/4$,
take $C_0=10/\rho$ and $J$ a sufficiently large integer
depending on $\rho$. For $z\le\rho |I|/8$ suppose
$$
 f(v,z)>\rho,\qquad M_v(z/K_0)\le J^{-2}M_v(z).
$$
There are at least two lengths above $z$, since one
alone leaves at least $|I|/8$ in $M_v(z)$. Of successive
pairs, at most $U/C_0$ have gap above $C_0z$ by charging
the intervening length to $M_v(z)$. At most $2U/J$
remaining pairs have last slack at least $z/J$ by the
preceding argument, charging disjoint gaps to $M_v(z/K_0)$.
Thus at least $\rho U/4$ long records have slack below
$z/J$.

On any parameter interval of length $z$ there are
$O(\inf U)$ records ever longer than $z$. Indeed $U$
is comparable throughout by the derivative bound. A
length above $z$ persists above $z/2$ on a fixed fraction
of the interval by Lipschitz continuity. Integrate the
count there. Slack below $z/J$ confines $v$ within
$2z/J$ of $B_i-P(B_i+C_i)$, since $L_i$ differs from
$B_i+C_i$ by less than $z/J$. Each such record therefore
meets only boundedly many of the $J$ equal children
with small slack. By counting incidences, the simultaneous
conditions above can hold in only $O_\rho(1)$ children.

For completeness integrate $f=\partial_{\ln z}\ln M_v(z)$
from $s$ to $|I|$ against $dz/z$. This gives
$\ln(|I|/M_v(s))$. We may omit scales below the fixed
threshold or above $\min(\rho |I|/8,|V|)$ at bounded
cost. The part with $f\le\rho$ costs at most
$\rho\ln(D/s)$. On each range $[a,K_0 a]$ the integral
over $M_v(z/K_0)>J^{-2}M_v(z)$ costs at most $2\ln J$,
since there $M_v(z)<J^2M_v(a)$. Thus this part costs
at most $2\ln J(1+\ln(D/s)/\ln K_0)$.

For the remaining scales bound $f$ by the indicator of
the simultaneous conditions. The integral is the average
over $0\le y\le1$ of $\ln J$ times the sum of these
indicators at $z=|V|J^{-y-i}$ for integers $i\ge0$ in
range. Jensen bounds the exponential of the integral
by the average of the products of weights $J$ at those
events and one elsewhere. For fixed $y$ cover $V$ by
intervals of the first retained length, with one possible
overlap at the end. Subdivide into $J$ children at each
level. Replacing the weight by its supremum in each
child increases the mean bound by a factor at most
$1+O_\rho(1)$ per level by the incidence estimate.
The total integrated product is therefore at most
$$
 2|V|(1+O_\rho(1))^{1+\ln(D/s)/\ln J}.
$$
Choose $\rho$ small, then $J$ large, then $K_0$ large
so the sum of the three exponents is less than $\eta$.
Dividing by $|I|$ proves (6).

We return to the dates in $[p,n)$ and condition on
$V_p=J_p-p/2=v$. The future base increments are fair
and independent of $V_p$. Take a cell of $D=\lfloor aW\rfloor$
consecutive dates in this window, $a>0$ fixed. Take a
block of integers $v$ within $[-AW,AW]$ of length
comparable to $\lambda D/(4\theta)$ with integer center
$v_0$ up to rounding and $|\theta(v-v_0)|\le\lambda D/4$.
Suppose an even date $2s$ in the middle tenth satisfies
$$
 \|K3^{s+v_0}4^{-s}\|\ge1/16,
$$
where the norm denotes distance to the nearest integer.
Call this a selected cell for the block. For uniform $v$
in that block and fair future increments, except with
probability $O(1/\Lambda)+o(1)$ for fixed $\Lambda\ge1$,
every cover of the dates
$$
 \|K3^{J_t}2^{-t}\|\ge1/256 \tag{7}
$$
in the cell by integer intervals of cardinalities $l_i$
satisfies $\sum_i l_i^{2/3}\gg D^{2/3}/\Lambda$.
The constants outside $o(1)$ are independent of $a$.

To prove this, fix the increments after $p$. Interpolate
$\theta(p/2+J_t-J_p)$ at spacings $\lceil C\log W\rceil$,
finishing the last block with extra increments and
extending linearly at both ends. Except with probability
$o(1)$ the slopes lie in $[0.7,0.9]$ and the graph
$P(t)$ differs from $\theta t/2$ by $O_M(W^{2/3})$
in the window, by binomial tails for large fixed $C$.
At $2s$ and parameter $v_*=\theta(s+v_0)-P(2s)$
the point is free. Any covering record would give an
integer $\xi_i3^{s+v_0}4^{-s}$ within $1/64$ of
$K'3^{s+v_0}4^{-s}$. The half in $K'$ costs
$2^{-\gamma H+O_M(W)}$. The same small perturbation
bound holds at all dates in the cell with the counts
under consideration.

Start at this point with scale $D$ as in (6). For a large
fixed integer $R$, at scale $D'$ with $d'=D'/R\ge1$
split the parameter interval into $R$ equal children.
At each child center $v'$ take a maximal $8d'$-separated
set of free times in the current time interval of length
$D'/2$. This set is nonempty since a single record cannot
cover that interval. Its size $b(v')$ satisfies
$M_{v'}(d')\ll d'b(v')$. Indeed the free times lie
within $8d'$ of it and the truncated parts of the
intervals can be taken within $d'$ of free endpoints.
Consequently for a uniform child,
$$
 \mathbb E\, b(v')^{-1}
 \ll \frac{d'}{\lambda D'}\int\frac{dv}{M_v(d')}
 \le R^{-9/10}
$$
by (6) with $\eta=1/20$, using the derivative bound
inside each child and choosing $R$ large.

Draw one uniform parameter by successive subdivisions.
At the chosen child divide each parent's mass equally
over its free times and repeat at scale $d'$, down to
a scale in $[1,R)$. For a path sampled by that mass the
expected mass of its node at depth $j$ is at most
$R^{-9j/10}$ by conditioning successively. Discard paths
whose node mass ever exceeds $\Lambda R^{-3j/4}$.
The expected discarded mass is $O(1/\Lambda)$ by Markov
and summation. Except on a fraction $O(1/\Lambda)$ of
parameters there remains at least half the mass. At each
such parameter any interval of length $l\ge1$ receives
$O_R(\Lambda(l/D)^{3/4})$ mass, by looking at the level
of comparable length. Descendants stay within a third
of the parent scale of their center, so distinct branches
at a level remain separated by at least seven times that
scale. All final times stay inside the original cell
with a fixed fractional margin.

Round the parameter to $\theta v$ with $v$ integral.
All rounding cells of the required block fit since
$v_*-\theta v_0=o(D)$. Every final time is within
$O_R(\log W)$ of a date satisfying (7). Otherwise, on a
surrounding integer interval $[u,w]$ of sufficiently
large such radius, the nearest integers $m_t$ satisfy
$2m_{t+1}=3^{J_{t+1}-J_t}m_t$. Thus
$\xi=m_t2^t3^{-J_t}$ is constant, with
$$
 v_2(\xi)\ge w,\qquad B_\xi\le\theta J_u,\qquad
 C_\xi\le u-\theta J_u .
$$
The last inequality uses the margin between $1/256$
and $1/64$. Interpolation, rounding and final child
uncertainty cost $O_R(\log W)$ and both coordinate
slopes exceed or equal $0.1$. The record therefore covers
the final time in its interior at the final parameter
center, a contradiction. Moving mass to the indicated
dates replaces $(l/D)^{3/4}$ by at most a constant times
$((l+\log W)/D)^{3/4}\ll (l/D)^{2/3}$ for $1\le l\le D$,
since $D\asymp W$ at fixed mesh. A failed integer
parameter costs its whole rounding cell. Counting these
cells proves the cover assertion.

## 4. From uncovered length to moves

Take a deterministic integer deadline $p\le j\le n$,
and suppose $F_j(r)=O(\sqrt W)$. Write $Q$ for the
moves in $[p,j)$. Use $G_\delta^j(v)$ for the part of
$G_\delta(v)$ before $j$, keeping the same list selected
on $[p,T(v)]$. Set both lengths to zero for $|v|>AW$.
For every $\epsilon>0$ a choice of $\delta$ from a fixed
finite set of positive constants, allowed to depend on
$r,j$ but independent of the random bits, gives
$$
 \mathbb E(G_\delta^j(V_p)-2Q)_+
                 \le\epsilon W+o(W). \tag{8}
$$
The finite set can be taken below any fixed positive
bound. For $j=n$ this uses $G_\delta$ itself.

First $2Q$ differs in first mean by $o(W)$ from the
number of dates of nonzero gap in $[p,j)$. Conditional
on the prefix at $p$, reorder by count. The lower site
is Haar and the initial degree is $|D_p|$. On
$|D_p|\le C_0\sqrt W$ apply (11) of L15406 with
$R=(C_0+2M+2)\sqrt W$. The duration is $O_M(W)$ so
boundedness after division by $W$ turns convergence in
probability into the mean estimate. Departures cost at
most $\sqrt{j-p}$ in expectation by the drift identity
and martingale variance. On the discarded part use the
duration bound and $\Pr(|D_p|>C_0\sqrt W)=O(1/C_0)$
by $F_p\le F_j$. Let $C_0$ increase.

Partition $[p,n)$ into cells of $D$ dates with a possible
last remainder. Partition the integral $v$ range as in
section 3, using comparable lengths at the ends. The
binomial atoms of $V_p$ are $O(1/W)$, and bounded below
by a positive multiple of $1/W$ depending on $A$ for
$|v|\le AW$, by Stirling's formula.

For an unselected cell the nearest integers on the middle
even dates $2s$, say $s=u,\ldots,w$, obey
$4m_{s+1}=3m_s$ since the total error is less than
$7/16$. Thus $\xi=m_s4^s3^{-(s+v_0)}$ is constant.
It satisfies $R_\xi\ge2w$, $B_\xi\le B_{v_0}(2u)$ and
$C_\xi\le C_{v_0}(2u)+3$ in the straight coordinates
of section 2. Both slopes exceed $0.1$, so even with
the parameter displacement at most $\lambda D/4$ the
interval covers length at least $D/20$ inside the cell
for every $v$ in the block. For a cell wholly before
$T(v)$ this is an earlier record retained at $\delta=a/40$.
Thus unselected cells contribute at most
$O(D(1+N_\delta(v)))$ uncovered length, where $N_\delta$
is the number retained. Only cells at record endpoints,
window boundaries or the remainder can contribute.

For selected cells we bound the expected number of tied
dates. The cells failing the cover assertion cost
$O_{A,M}(W/\Lambda)+o(W)$ in mean by the atom upper bound
and independence of the future base increments. An
excursion already in progress at $p$ touches at most one
cell containing a tie before its first return, with a
possible additional boundary cell. Each later excursion
starts with a departure. By section 2 of L15406 its
conditional duration tail is $O(l^{-1/2})$, also under
truncation. With $O_M(\sqrt W)$ expected departures the
expected number of excursions of length at least $D$
is $O_M(\sqrt{W/D})$. Each touches at most two cells
with ties. The sum of lengths to power $2/3$ for shorter
excursions has expectation $O_M(\sqrt W D^{1/6})$ by
summing the same tail. Each meets at most two cells.

Dates satisfying (7) at a tie cost $O_M(\sqrt W\log H)$
in expectation. To see this use the integer lift. Except
on probability $O(H^{-3})$, both word offsets
$T^t y-3^{J_t(y)}2^{-t}y$ through $n$ are at most $H^{10}$
at every date by their means $t/4$. Every base word block
of length $l=\lceil C\log H\rceil$ has at most $0.6l$
ones by a union bound for large fixed $C$. If the $l$
preceding steps were holds at zero, both words have the
same suffix. The difference of their offsets contracts
to at most $2H^{10}3^{0.6l}2^{-l}<1/256$. The site
difference at a tie is an integer for the lift, so (7)
fails there. Charge the first $l$ dates once at the start
and after each return.

On the remaining selected cells cover (7) by the short
excursions and those singleton ties. The cover assertion
bounds the expected number of such cells by
$$
 O_M\left(\frac{\Lambda\sqrt W(D^{1/6}+\log H)}
                    {D^{2/3}}\right).
$$
Hence selected cells cost at most
$O_{A,M}(1/\Lambda+(1+\Lambda)\sqrt a)+o(1)$ tied dates
after division by $W$. These estimates can all use the
whole window, since $F_n-F_p\le\sqrt{n-p}$.

Finally take $J$ meshes $a=a_0 2^{-i}$, $0\le i<J$.
By disjointness $\sum_i a N_{a/40}(v)\ll_M 1$ since
a clipped length contributes at most a constant times
itself divided by $W$. At some mesh the expected
unselected cost divided by $W$ is $O_M(a_0+1/J)$.
Choose $\Lambda$ large, $a_0$ small and $J$ large, all
before taking the height limit. This proves (8).

Put $q=\lfloor G_\delta^j(V_p)/2\rfloor$. Expose the
prefix and the future hold stream. The fresh walk $S$
of move signs starts at zero. Optional sampling at
$Q\wedge q$ followed by the second moment of the unused
signs gives
$$
 F_j(r)\ge \mathbb E|D_p+S_q|-\sqrt{\mathbb E(q-Q)_+}.
 \tag{9}
$$
The first term is at least $\mathbb E|S_q|$ by symmetry,
hence at least $\mathbb E\sqrt{G_\delta^j(V_p)/\pi}-O(1)$.
For $|v|\le AW$ the deleted length is at most
$(T(v)-j)_+$. By (5),
$$
 G_\delta^j(v)\ge\min(T(v),j)-H-o(W).
$$
This is uniform over the finite mesh choices. If
$(j-H)/W\to u\ge0$, (4) and $V_p/W\Rightarrow Z$
give the lower bound with $\min(\psi(Z-x),u)$ and
restriction to $|Z|\le A$ after $\epsilon\downarrow0$.
For a later deadline use monotonicity and $j=n$ once
the deadline exceeds $n$. For finite $u$ take $M>u+1$.
We may always restrict to subsequences of bounded
normalized cost at the tested deadline. Let $A$ increase
with $M\ge40(1+A+B)$ chosen for each $A$. This proves
the lower bound in (b).

For (a), reduction cancels at most $o(\sqrt m)$ factors
of three from the denominator. Thus $H=2m+o(\sqrt m)$,
$d=2m+o(\sqrt m)$, $W\sim\sqrt m$ and $x_H\to x$.
The last lower bound and (2) agree, including when
$u=0$ or $u=\infty$. The argument treated both signs
of the count fluctuation around the denominator at once.

## 5. Strict gain and characterization of equality

Suppose $x_H\to x$ and $F(r)/\sqrt W\to h_0(x)$.
Taking $M=40(1+A+B)$ and $p=p_M$ as before, we claim
$$
 \lim_{A\to\infty}\limsup_{H\to\infty}
      F_{p_M}(r)/\sqrt W=0. \tag{10}
$$
Indeed in (9) take $j=n$, so $q\le2MW$. For a standard
normal $Y$ let
$g_s(w)=\mathbb E|w+\sqrt s Y|-\mathbb E|\sqrt s Y|$.
It is increasing and convex on $w\ge0$ and decreases
with $s$ there by its derivative in $w$. Uniformly for
$k\le2MW$ and real $w\ge0$,
$$
 \mathbb E|w+S_k/\sqrt W|-\mathbb E|S_k/\sqrt W|
 \ge g_{2M}(w)-o(1).
$$
Indeed along each $k/W\to s$ couple by quantiles with
$\sqrt s Y$. The mean error tends to zero by bounded
second moments, uniformly in the translation by the
Lipschitz bound. Jensen thus adds at least
$g_{2M}(F_p/\sqrt W)-o(1)$ to the lower estimate before
sending $A$ to infinity. At any fixed positive argument
this gain is at least a positive multiple of $1/\sqrt M$
by integration of the derivative. The discarded Gaussian
tail is exponentially small in $A^2$. This proves (10).

Now suppose $cW\le H-d\le CW$ with $0<c\le C$ fixed.
Take $A>B+3$, $M\ge40(1+A+B+C)$ and $\delta<1/4$.
The first retained record is $K$ itself, ending at $d$.
All intermediate records of positive length start after
$d$ and end before $T(v)$. For them put
$$
 \lambda_i=(R_i-L_i)_+,\qquad
 s_i=L_i-\max(0,B_i)-\max(5,C_i).
$$
The slack $s_i$ is nonnegative there since both coordinates
at the left endpoint are large. Since $K$ is a positive
integer and $K'=K+1/2$, we have $B_K=-\theta v_3(K)\le0$
and $C_K=5$. In the product in (5) the cost at three
and infinity for each retained intermediate record is
therefore at most
$$
 \max(0,B_i)+\max(5,C_i)=L_i-s_i.
$$
Hence, summing over intermediate records,
$$
 \begin{aligned}
 G_\delta(v)&=T(v)-d-\sum_{\lambda_i\ge\delta W}\lambda_i,\\
 G_\delta(v)&\ge T(v)-H+
            \sum_{\lambda_i\ge\delta W/2}s_i-o(W).
 \end{aligned} \tag{11}
$$
The second line uses monotonicity from $\delta/2$.

Center intervals $I,I'$ of radii $W,2W$ at $b-H/2$.
For each intermediate record reaching length $\delta W$
in $I$, put $m_i=\max_I\lambda_i$. Whenever positive
in $I'$ it is still intermediate by disjointness and
its fixed right endpoint. Its length is $O_C(W)$ there.
Where positive its two possible slopes are $2$ and
$-\theta/\gamma$. Thus its sum on the integers of $I$
is $O(m_i^2)$, including when the peak lies outside $I$.
On a subinterval in $I'$ of length $\gg_C m_i$ adjacent
to a maximizer it stays above $m_i/2$. There $s_i$ is
nonnegative with slopes $-2,\theta/\gamma$, so its
integer sum on the longer linear piece is $\gg_C m_i^2$.
Here $m_i\ge\delta W\to\infty$. Therefore the sum of
slacks in the second line of (11) over $I'$ dominates
a fixed multiple of the lengths in the first over $I$.

If these lengths sum to at least $cW^2/2$, the slacks
supply an integrated gain $\gg_C cW^2$ over $I'$.
Otherwise the first line already gives that gain on $I$.
Outside use (5). On $I'$ we have $G_\delta\le T-d=O_C(W)$
and each atom of $V_p$ costs at least a constant depending
on $B$ times $1/W$. Taking square roots thus adds a fixed
positive amount to the normalized lower estimate in (9),
independent of $A,M$ and the chosen fixed mesh. Take
$\epsilon$ sufficiently small and $A$ sufficiently large.
This proves the strict gain, uniformly by subsequences.

Return to a sequence attaining the bound in (b), so (10) holds. For each fixed $\alpha>0$
an even date $\alpha H\le2s\le H$ with
$\|K'(3/4)^s\|\ge1/16$ forces
$F_{\lceil2s+201\sqrt H\rceil}(r)\gg_\alpha\sqrt W$
by the single active pair estimate of L15785, section 4,
at vertical coordinate zero. The lift agrees through
this deadline. By (10) such dates are eventually absent
up to $H-(M_\alpha+300)W$ for some fixed $M_\alpha$.
Take first $\alpha=1/3$ to fix the right endpoint
$H-C_0W$. For each smaller fixed $\alpha$ the two
excluded ranges overlap eventually. By a slow diagonal
choice all even dates from a diverging $o(H)$ up through
$H-C_0W$ are inactive.

Let $u,w$ be the first and last indices $s$ in that run.
As in section 4 the nearest integers $m_s$ give a common
$\xi=m_s4^s/3^s$. Put $e=K-\xi$, $r_0=r-e$. At $u$,
the denominator of $e$ divides $3^u$ and
$|e|\le1/2+(4/3)^u/16$, hence $H(e)=o(H)$. At $w$,
$v_2(r_0)\ge2w\ge H-C_0 W-O(1)$. The reduced denominator
of $r_0$ equals that of $r$ since $b\sim H/2$, and
$H(r_0)=H+o(1)$ since $\log r=\gamma H+O(W)$.

For each fixed sufficiently large $M$,
$F_{p_M}(e)=F_{p_M}(r)$ by the congruence. To compare
with $F(e)$, restart the pair for $e$ at $p_M$. Both
counts are within $\gamma p_M/(4\theta)$ of $p_M/2$
except with exponentially small probability. There the
translated count clears the denominator, and its factor
$2^{-p_M}3^{J_{p_M}(U+e)}e$ is exponentially small.
By (2) of L15406 the ordered intercept is integral
and its log size, using $\log(2+|\cdot|)$, is bounded
by $O(1+|D_{p_M}(e)|)$ plus the logs of two plus the
two offsets. Those logs have means $O(\log H)$ by
the first moments. On the exception the log height is
$O(H)$ by the word formula. Thus (3) of L15406 and
Jensen give
$$
 F(e)-F_{p_M}(e)\ll1+W^{1/4}+\sqrt{\log H}=o(\sqrt W).
$$
Take (10) to obtain $F(e)=o(\sqrt W)$. By the translation
triangle inequality $r_0$ still attains equality. Its
valuation deficit is $O(W)$, so the strict gain forces
that deficit to be $o(W)$. Conversely any decomposition
in (b) preserves the reduced denominator and height
up to the same errors. Apply (3) at $t_0=0$ to $r_0$
and use the triangle inequality. This proves (b).

## 6. Optimizing the denominator

For the derivative, integrate the translated Gaussian
density by parts on both half-lines. This gives
$$
 h_0'(x)=\frac1{2\pi}\int_0^\infty
 \frac{\sqrt2 e^{-(x-v)^2}-\sqrt{\theta/\gamma}e^{-(x+v)^2}}
      {\sqrt v}\,dv.
$$
After multiplication by $e^{x^2}$ the result is strictly
increasing, negative at zero and eventually positive.
Thus the minimizer $x_*$ is unique and positive.

By L15785(b) a bounded value of $F/H^{1/4}$ forces
$|\log|z|-2b|=O(\sqrt H)$. This rules out $H=\theta b$
at large height since $\theta<2$. Hence $x_H$ stays
bounded. Apply (b) on subsequences and use
$\sqrt W/H^{1/4}=2^{-1/4}$. Equality forces $x_H\to x_*$
and then the decomposition, which also suffices. Finally
$2^n/3^{\lfloor n/2+x_*\sqrt{n/2}\rfloor}$ has height
$n$ eventually and attains the limiting value by (b).
This proves (c).
