---
name: theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/_proof
desc: |
  Separate count gaps at the ternary boundary. Restart
  at equal times with differing depths and use independent
  fluctuations on distinct blocks. For exact dates compare
  two averages on a common grid before copying a group.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/_index|statement]]
and its assumptions. Write $\log=\log_2$, $\theta=\log 3$,
$J_t$ for the number of odd departures in $t$ steps, and
$\|\cdot\|$ for distance to the nearest integer. Parts (a)
and (b) use different comparisons. Sections 1 to 7 prove
(a). Sections 8 to 10 prove (b).

## 1. Common bits

Expose a uniform binary stream from the low end. The next
parity on any affine row of odd slope is the next bit or
its complement, given the past. A single parity word is
therefore fair. Write
$$
 T^t x=3^{J_t(x)}2^{-t}x+U_t(x).
$$
The additive term starts at zero and has mean $t/4$ on a
fair row by the recursion $U_{t+1}=(3^b U_t+b)/2$ with
next parity $b$. The site on a fixed prefix is affine
in the unread quotient with slope multiplied by $3^{J_t}$.
Thus equality of sites **and adjusted counts** for two
rows with slopes $3^{e_i}$, adjusting by adding $e_i$,
is determined by the prefix. Such equality persists.

For $x,3^g x+I$ with $g\ge0$ integral, $I\in\mathbb Z[1/3]$,
write $\beta=\max(0,-v_3(I))$ with value zero at $I=0$,
and $H=\ln(2+|I|/(1+3^g))$. The paper's pair lemma T2
bounds failure of this equality after $n$ bits by
$$
 O\left((1+g+\sqrt\beta+\sqrt H)/\sqrt n\right).             \tag{3}
$$
For $\beta+H=o(n)$, $g/\sqrt n\to a<\infty$, failure tends
to $\operatorname{erf}(a)$. Prefix determination allows
arbitrary lifts of the first row's uniform low bits.

We also use the one-block argument of *Separated scales*
in the paper. On a fixed list of $3^{e_i}x+I_i$, with
$0\le e_i=O(n)$, $I_i\in\mathbb Z_2$, and every pairwise
exponent difference divided in magnitude by $\sqrt n$
tending to infinity, the $J_n$ centered at $n/2$ and
divided by $\sqrt n/2$ converge to independent standard
normals. To specify the extension in exponent range,
each adjusted difference stays between half and twice
its original magnitude with high probability by the
martingale maximal inequality. In the conditional
parity correlation estimate `late_parities_affine_law`
used there at lags $l\ge\epsilon n$, the distance of this
difference to $2^{l-1}\mathbb Z$ is still its magnitude.
Thus the mean of the predictable sign products for a
pair tends to zero in second mean by summing correlations
and then sending $\epsilon$ to zero. The covariance sums
converge to the identity. The bounded-increment normal
argument there applies unchanged. Only reductions of the
intercepts on the finite binary grid are required.

In each use of the finite-place theorem below the places
are $\infty,2,3$. After passing to fixed dimension and
fixed bases, products $\le2^{-cL}$ at integer heights
$\le2^{CL}$ with $L\to\infty$ would force a fixed nonzero
rational relation on a subsequence. Dimension one uses
the product formula. We never vary dimension within this
inference.

## 2. An estimate near the last ternary digit

Let $1\le|z|\le3^e$, $3\nmid z$. For the gap $D_t$ of
odd counts on $U,U+z/3^e$ we need, for each fixed $B$,
$$
 \frac1{e^{1/4}}\min_{|t-2e|\le B\sqrt e}|D_t|
                 \longrightarrow\infty
                 \quad\text{in probability}.                \tag{4}
$$
Here $e$ is a depth. Replace $z/3^e$ by a positive integer
$K$ agreeing through $4e$ bits. Set $T_*=2e$, $W=\sqrt e$.

First fix $|q|\le C W$ integral. For any sufficiently
large fixed $A$ depending on $C$, put $D=AW$,
$m=\lfloor D\rfloor$. There are $\gg A$ dates $2s$ separated by
$20W$ in $[T_*-3D,T_*-D/1000]$ with
$$
                     \|K3^{s+q}/4^s\|\ge1/8 .                \tag{5}
$$
Indeed set $s=e-q-i$, $1\le i\le m$, and take
$a_0\equiv-z4^{q-e}\pmod{3^m}$. Division of $3^eK-z$
by $4^s$ is exact. Reducing the quotient modulo $3^i$
gives
$$
 K3^{s+q}/4^s\equiv z4^{-s}3^{-i}+a_0(4/3)^i\pmod1.
$$
The first term is exponentially small. Let $x_i$ be
centered residues modulo one of the second term, $x_0=0$.
Then $c_i=3x_i-4x_{i-1}$ are integers of magnitude at
most three, $c_1=\pm1$, and
$$
 0<\left|\sum_{i=1}^m4^{m-i}3^{i-1}c_i\right|
                  =3^m|x_m|\le3^m/2.
$$

Take a sufficiently large fixed $P$. Join successive
nonzero positions at gaps $\le m/P$. If fewer than
$P/1000$ positions separated by $m/P$ could be selected
in $[m/1000,m]$, the total widths of the groups would
be at most $m/100$. Indeed enlarge a maximal packing
there to intervals of radius $2m/P$ and include the
initial segment enlarged by $m/P$. This covers every
joined gap. Each group from $l$ to $r$ contributes
$4^{m-r}3^{l-1}v$ with $|v|\ll4^{r-l}$ and $v_2(v)\le1$
by reduction modulo four. There are at most $P+1$ groups.
Use these contributions as coordinates and at infinity
replace the first coordinate form by the sum. Since the
first group starts at 1, the product is
$$
 \ll_P 3^m4^{-(m-r_1)}\prod_{j>1}|v_j|
 \ll_P (3/4)^m4^{m/100}.
$$
The heights are $O_P(4^m)$. No fixed relation is possible,
since successive binary valuations differ by at least
$2m/P-1$. Taking $P=\lfloor A/20\rfloor$ proves (5).
Each nonzero $c_i$ touches a phase at distance at least
$1/7$, and $2(m/P-1)>20W$. The choice of $A$ absorbs
the $q$ shift at both ends.

## 3. Active dates on a set of positive probability

Call $t$ active if $\|K3^{J_t(U)}2^{-t}\|\ge1/256$. For a
set of dates write $\mathcal H$ for the least sum of
cardinalities to power $\alpha=2/3$ in a cover by
integer intervals. Write $I_s=[2s-w,2s+w]$,
$w=\lfloor\sqrt s\rfloor$. For any event $E$ of probability at
least $\epsilon>0$ one can choose a common integer
$q=O_\epsilon(W)$ so that at all the centers in (5),
for any fixed finite list of sufficiently large $A$,
$$
 \mathbb E[1_E\mathcal H(\text{active dates in }I_s)]
                     \gg_\epsilon W^\alpha .                 \tag{6}
$$
The constant is independent of the list. We give the
local interval argument since a bound in unconditional
mean alone would not suffice.

### A reciprocal integral

For a piecewise linear graph $P$ of slopes in $[0.7,0.9]$
put $B_v(t)=P(t)+v$, $C_v(t)=t-B_v(t)$. For each
$\xi\in\mathbb Z[1/3]$ form the open interval $(L,R)$
using
$$
 \begin{aligned}
 B&=-\theta v_3(\xi),\quad C=\log(64|K+1/2-\xi|),\\
 R&=\min(4s,v_2(\xi)),\quad
 L=\max(B_v^{-1}(B),C_v^{-1}(C)).
 \end{aligned}
$$
At zero use $B=0$, $R=4s$. Distinct nonempty intervals
have disjoint closures by the product formula on their
difference, whose three bounds at a common $t$ have
product $\le2/64$. Only finitely many occur in compact
time and parameter ranges. Call points outside the open
intervals uncovered.

Suppose $x$ is uncovered at $v_0$. Work on
$H=[x-D/4,x+D/4]$ and the interval $V$ centered at $v_0$ of length
$\lambda D$, $\lambda=10^{-3}$. Let $l_i$ be lengths
clipped to $H$, and $M_v(a)=|H|-\sum_i(l_i-a)_+$.
No $l_i$ exceeds $7|H|/8$ because $L$ is $10$-Lipschitz
in $v$ and $R$ is fixed. For $1\le a\le D/4$ we claim
$$
               \int_V M_v(a)^{-1}\,dv\ll_\eta(D/a)^\eta
                    \qquad(\eta>0).                          \tag{7}
$$

For fixed $K_0,D_0,\rho>0$ take any ordered list of at
least two intervals with $l_i\ge z/K_0$ and
$L_{\rm last}-R_1\le D_0 z$. Write $P_3=B_v$,
$P_\infty=C_v$, and $d_{i,j}$ for their respective
slacks over $B_i,C_i$ at $L_i$. For all sufficiently
large $z$ the internal gap sum $G$ satisfies
$$
 \sum_{j=3,\infty}\left(\sum_i d_{i,j}-
   \max_i(d_{i,j}-P_j(L_i)+P_j(L_1))\right)
                      \le G+\rho z.                          \tag{8}
$$
Indeed the list has bounded size. Use the differences
from the first record as coordinates, changing basis
at each place to differences from the record minimizing
the corresponding value among $-R_i,B_i,C_i$. The log
product is at most the sum of all three columns less
their three minima. This equals $G$ less the left side
of (8), using the original endpoints. Internal gaps
survive clipping. Multiplication by
$2^{-R_1}3^{\max_i B_i/\theta}$ makes the differences
integral, preserves the product, and gives height at most
$2^{L_{\rm last}-R_1}$. A violation therefore forces a
fixed relation with coefficient sum zero. Its earliest
nonzero term has uniquely smallest binary valuation,
since the $R_i$ increase by at least $z/K_0$ and only
the last can be capped. This proves (8).

Write $U=M_v(z)/z$, $f=\#\{l_i>z\}/U\le1$. Then $f$
integrates against $dz/z$ to $\ln(|H|/M_v(a))$ from
$a$ to $|H|$. Fix a small $\delta>0$, then large
integers $H_0,K_0$ in that order. At scales
$$
 z\le\min(\lambda,\delta/16)D,\quad f>\delta,\quad
 M_v(z/K_0)\le H_0^{-2}M_v(z),
$$
above a fixed threshold, at least $\delta U/4$ intervals
longer than $z$ have total slack below $z/H_0$.
Pair each long interval except the first with its
predecessor among long ones. At most $U/D_0$ pairs
are farther apart than $D_0 z$, with $D_0=10/\delta$.
In each closer pair insert all intervening intervals of
length at least $z/K_0$. Each maximum in (8) leaves at
least $\min(d_{{\rm last},j},z/10)$ from the slack sum
because the left endpoints differ by at least $z$.
Thus with $\rho=1/(2H_0)$ a large last slack charges
$z/(2H_0)$ in gaps. These sum to at most $M_v(z/K_0)$,
so at most $2U/H_0$ pairs are charged. There cannot be
just one long interval since then $U<1/\delta$ would
violate the bound on a single length.

In an interval of parameters of length $z$, put
$U_*=\min U$. We have $|\partial_v\ln M_v(z)|\le10/z$
almost everywhere by counting the long intervals.
Only $O(U_*)$ records are ever long there, by persistence
above $z/2$ for a fixed fraction of the interval and
the bound $2U$ on that count. Small slack confines
$v$ within $O(z/H_0)$ of $B_i-P(B_i+C_i)$. Counting
incidences shows that only $O_\delta(1)$ of the $H_0$
equal children can contain a parameter as above.

For completeness, scales outside the fixed cutoffs
cost $O_{\delta,H_0,K_0}(1)$ in the integral of $f$,
and $f\le\delta$ costs at most $\delta\ln(D/a)$.
Scales with $M_v(z/K_0)>H_0^{-2}M_v(z)$ cost at most
$2\ln H_0$ in each $[aK_0^i,aK_0^{i+1}]$, by integrating
up to their supremum and using monotonicity. For the
remaining scales take $z=D H_0^{-u-i}$ with $u$ uniform
in $[0,1)$ and integer $i$. Their log length equals
$\ln H_0$ times the expected number selected. At the
first scale below the upper cutoff tile $V$ by intervals
of length $z$, allowing one overlapping end interval.
Subdivide each parent into $H_0$ children. Charging
factor $H_0$ on the indicated children and one elsewhere
multiplies integrated weight per level by at most
$1+O_\delta(1)$. Jensen's inequality bounds the mean
exponential of the remaining log length by
$2(1+O_\delta(1))^{1+\ln(D/a)/\ln H_0}$. Choosing the
three parameters successively proves (7).

### From the real parameter to a count

Fix the parity increments of the lower row on the window
from $t_0=2s-2w$ to $2s+2w$, including enough extra
increments to finish a mesh block. Leave $J_{t_0}$
unexposed. Interpolate $\theta(J_t-J_{t_0}+t_0/2)$
at spacings $\lceil C_1\ln w\rceil$ with sufficiently
large $C_1$, extending linearly. Except on $o(1)$ mass
the graph $P$ has the required slopes, with interpolation
error $O(\ln w)$ and $P(2s)-\theta s=o_P(W)$ by binomial
tails. At $v_0=\theta(s+q)-P(2s)$, $2s$ is uncovered.
Otherwise $\xi3^{s+q}4^{-s}$ is integral and within
$1/64$ of $(K+1/2)3^{s+q}4^{-s}$, contradicting (5).

Start with $x=2s,D=w$ and uniform $v\in V$. Divide $V$
into $R_0$ equal children for a large fixed integer
$R_0$, setting $a=D/R_0$. At each child center $v'$ take
a maximal $8a$-separated set of uncovered points in $H$.
If $x$ became covered, the left endpoint is within
$10\lambda D$ of $x$, so the set is nonempty. Its size
$b(v')$ satisfies $M_{v'}(a)\ll ab(v')$ by covering the
uncovered set and charging each interval up to length
$a$ to its uncovered end, allowing $2a$ at the boundaries.
By (7) and the log derivative bound,
$$
 \mathbb E_{v'} b(v')^{-1}\ll
 \frac a{\lambda D}\int_V\frac{dv}{M_v(a)}
                      \le R_0^{-9/10}
$$
for sufficiently large $R_0$, using $\eta=1/20$.
In the chosen parameter child choose uniformly among
its time points, recenter there, and repeat at scale $a$
until the next scale would be below one. Conditional
on the preceding choices the parameter is still uniform
in its interval.

For fixed $v$, discard paths whose mass at level $i$
ever exceeds $\Lambda R_0^{-3i/4}$. On a sampled path
the mean of this mass over paths and $v$ is at most
$R_0^{-9i/10}$. Thus except on parameter fraction
$O(1/\Lambda)$, at least half the mass survives. At
each such parameter the remaining measure on an interval
of length $l\ge1$ is $O_{R_0}(\Lambda(l/w)^{3/4})$,
using the smallest tree scale at least $l$ and sibling
separation. Descendants stay within a third of their
parent scale of the parent point.

Round $v$ to the nearest $\theta(j-t_0/2)$. When
$J_{t_0}=j$ there is an active integer within
$O_{R_0}(\ln w)$ of each terminal point. Otherwise
the nearest integers $m_t$ to $K3^{J_t}2^{-t}$
on a surrounding interval $[u,r]$ obey
$2m_{t+1}=3^{J_{t+1}-J_t}m_t$ since $5/256<1$.
The common $\xi=m_t2^t3^{-J_t}$ then has
$R\ge r$, $B\le\theta J_u$, $C\le u-\theta J_u$,
using the exponential smallness of $3^{J_u}2^{-u}$.
Both graph slopes are at least $1/10$. They absorb the
$O_{R_0}(\ln w)$ interpolation and rounding errors for
a sufficiently large surrounding radius. This covers
the terminal point at its own parameter center, a
contradiction. Moving mass to these active dates gives
interval mass $O_{R_0}(\Lambda(l/w)^{2/3})$ for
$1\le l\le3w$ by absorbing the logarithm. Thus the
cover cost is $\gg w^\alpha/\Lambda$.

Finally restrict $E$ to a bucket
$|J_{2e}-e-q|\le\lambda W/(100\theta)$ retaining mass
$\gg_\epsilon1$ by binomial tightness. For the fixed
finite list, centered counts change by $o_P(W)$ across
the tested windows and the intervening dates. Thus
the rounding cell of $J_{t_0}$ lies inside $V$ on this
restriction except on $o(1)$ mass. At most $O(w/\Lambda)$
full cells can lack the cover bound, since each has
length $\theta$. Given the increments the largest
binomial atom is $O(1/W)$. Choosing $\Lambda$ large
depending on $\epsilon$ proves (6), without conditioning
the binomial law on $E$.

## 4. Excursions before the boundary

Stop by $L=\lfloor T_*-B_0W\rfloor$, $B_0>B+1$, the
first time $\tau$ that $|D_t|\ge M\sqrt{T_*-t}$ for
fixed $M\ge1$. Use infinity if there is no stop. Put
$e_i=\Pr(\tau>i,D_i=0,D_{i+1}\ne0)$. Away from zero
the conditional mean increment of $|D_t|$ vanishes.
Increasing the weight up to the stopping time gives
$$
 \sum_{i<L}\frac{e_i}{\sqrt{T_*-i}}\le
 \mathbb E\frac{|D_{\tau\wedge L}|}
                 {\sqrt{T_*-(\tau\wedge L)}}\le M+1.          \tag{9}
$$
At a nonzero gap $j$ the conditional mean time to a move
is at most $4+v_2(j)$. Indeed $l$ consecutive holds force
the current difference to vanish modulo $2^l$, with
coefficient $3^{|j|}-1$ on a uniform row up to a unit.
Its valuation is at most $2+v_2(j)$ by successive
squaring. Summing the tail gives the bound. The next
move is a fair sign because agreement is predictable.
A fresh excursion from one thus has duration tail
$O((1+t)^{-1/2})$ at time $t$. Stop the embedded walk
at zero or $\lceil\sqrt t\rceil$. Its chance to reach
the top is the reciprocal of the height, and expected
visits to any positive level before stopping are at most
two. Sum the mean waits and use Markov's inequality.

Suppose $E=\{\tau=\infty\}$ has mass $\ge\epsilon$
along a subsequence. Use (6) with a fixed finite list
of shells $D=AW$ in ratio $10^5$, starting sufficiently
far back. On a shell let $l=\lfloor T_*-4D\rfloor$,
and let $b_D$ be the probability that $\tau>l$ and a
nonzero excursion present at $l$ began at a departure
$i\le T_*-5D$. Then $\sum_D b_D\ll_M1$. Indeed the
gap at $l$ has magnitude at most $3M\sqrt D$. From any
such gap the conditional chance of a return in the next
$\lfloor D/2\rfloor$ steps, ignoring the stop, is
$\gg_M1$. To see this, exit successive symmetric
intervals of radius $\lceil\delta\sqrt D\rceil$ or
the current gap if smaller, toward zero. Each exit has
mean time $O_M(r^2+r\log D)$ at radius $r$ by the walk
bound $2r$ on visits per level and summing valuations
on an interval. Exit toward zero within four times that
bound has probability at least $1/4$. For small fixed
$\delta$ depending on $M$ the $O_M(1/\delta)$ allowances
fit. The return windows are disjoint between shells.
Each counted departure must have survived at least
$(T_*-i)/6$ steps. Sum first over the possible return
windows per departure, then use its tail and (9).

The matching upper bound for each center on this shell is
$$
 \frac{\mathbb E[1_E\mathcal H(\text{active dates in }I_s)]}
      {W^\alpha}
 \ll b_D+W^{-\alpha}
   +\sum_{T_*-5D<i\le2s+w}\frac{e_i}{\sqrt{W+|2s-i|}}.       \tag{10}
$$
Charge the full window to old excursions as above. For
the other nonzero gaps cover by excursion intersections.
Departures since $2s-2w$ cost $O(W^{\alpha-1/2})$
each in conditional mean by the tail. For earlier ones
multiply the full cost by survival to the window.

For ties put
$$
 V_t=\frac{U_t(U+K)-3^{D_t}U_t(U)}{1+3^{D_t}} .
$$
At an active tie $|V_t|\ge1/512$ since the actual
difference is integral. The recursion of Section 1
has a bounded additive term, zero for a hold at zero.
The conditional mean square root of the multiplier
is at most $\kappa=(1+\sqrt3)/(2\sqrt2)<1$. For opposite
parities the multipliers are $3/(2+4z),3/(6-4z)$ with
$z=3^{D_t}/(1+3^{D_t})$, so convexity gives this same
bound. Thus $\sup_t\mathbb E\sqrt{|V_t|}<\infty$.
For $\rho>0$ with $e^\rho\kappa<1$ apply the recursion
to $\mathbb E[1_{\tau>t}e^{-\rho|D_t|}\sqrt{|V_t|}]$.
Its coefficient is at most $e^\rho\kappa$ and the added
cost is
$$
 O\left(e_t+\mathbb E[1_{\tau>t,D_t\ne0}e^{-\rho|D_t|}]\right).
$$
From any starting gap the expected weighted occupation
of a nonzero excursion through return is bounded, using
at most $2j$ expected visits to absolute level $j$ and
the wait estimate above. Summing on $I_s$ therefore
bounds active tie singletons by $O(1+\sum_{i\in I_s}e_i)$
in expectation. This fits (10).

Average (10) over the separated centers. Each kernel
averages to $O(1/\sqrt D)$ by summing inverse square
roots. Equations (5) and (6) force
$$
 1\ll_\epsilon b_D+W^{-\alpha}+
   \sum_{T_*-5D<i\le T_*-D/2000}\frac{e_i}{\sqrt{T_*-i}} .
$$
These ranges are disjoint. Summing over an arbitrarily
large fixed number of shells contradicts (9) and the
bound on $\sum b_D$. After the stop there are at most
$2(T_*-\tau)$ further steps through $T_*+BW$. The
chance of losing half the gap is $O(M^{-2})$ by the
martingale maximal inequality. Taking $M$ arbitrarily
large proves (4).

## 5. A count estimate and a restart at equal times

Take even $n$, $G\to\infty$, $G\le n^{1/4}$. Put
$$
 B=n/G^{1/5},\quad K=n/2+\lceil B\rceil,\quad L_0=n/G^{4/5}.
$$
On the binary group of order $2^n$, let $F$ be any
test of modulus at most one of the counts at $n$ on
$3^{e_i}v+I_i$, $0\le e_i\le n/G$, $I_i\in\mathbb Z_2$.
With normalized Fourier coefficients and $s$ the
centered residue of $3^{-K}\xi\bmod2^n$, we claim
$$
 \sum_{0<|s|/2^n\le3^{-K}2^{L_0}}|\widehat F(\xi)|^2
                        \ll_{a,\ell} G^{-a}\quad(a>0).        \tag{11}
$$
Write $4^p3^{K-p}s/2^n=a_p+q_p$ for $0\le p\le n/2$
with nearest integer $a_p$ and centered error $q_p$.
The first nonzero $a_j$ occurs by $n/2-\Omega(B)$ since
the last magnitude is at least $3^{\lceil B\rceil}$,
and $\log(2+|a_j|)=O(1+L_0)$. Every later $a_p$ is
nonzero. The digits $c_p=3a_{p+1}-4a_p$ have magnitude
at most three, and
$$
 4^L a_j+\sum_{i<L}4^{L-1-i}3^i c_{j+i}=3^L a_{j+L}.
$$
Use the powers of $10^6$ between $n/G^{0.7}$ and
$n/G^{0.3}$ as scales $L$. At each such scale group
the nonzero summands as in Section 2, starting at the
leading term. Total width exceeds $L/1000$ for any
sufficiently large fixed grouping parameter $P$.
Indeed the first group is nonzero by the prefix identity
and has remaining factor $O((|a_j|+12)4^{w_1})$ for
width $w_1$ after removing its common power of four.
Other groups have the same form as before. Now replace
the first coordinate by the sum at **three**, giving
product at most $3^{-L}4^{L/1000}2^{o(L)}$ if the
claim fails. The heights are at most $2^{2L+o(L)}$
and the same valuation separation excludes a relation.

Group possible $j$ in bins of length
$\lfloor L_{\min}/10^6\rfloor$. For a bin starting at $b$,
divide $[b+\lfloor L/20000\rfloor,b+2L]$ into cells
of length $\lceil L/P\rceil$, shortening the last.
A fixed positive fraction contain nonzero digits for
each frequency in this bin. Indeed the joined gaps
after $j+\lceil L/10000\rceil$ have total length at
least $L/2000$ after discarding one crossing gap.
Each is covered by occupied cells enlarged by one
cell on both sides. This works for all scales since
$L_{\max}=o(B)$.

Choose a uniform cell $[p,r]$ at each scale, independently.
Take translation $V_L=\sum_{a=p}^{r+1}\epsilon_a(4/3)^a$
with independent fair bits. The phase of $(4/3)^a$ at
frequency $\xi$ is $q_a$ modulo one. Each nonzero digit
forces one of the adjacent errors to have magnitude
at least $1/7$. Thus the expected squared modulus of
the character difference at $V_L$ is bounded below by
an absolute positive constant. By Parseval the mass
on the bin is bounded by a constant to power $m$, the
number of scales, times the expected squared norm of
the mixed difference using these $m$ translations.

For a branch with previous translations chosen, adding
$V_L$ does not alter the first $2p$ bits. At that cut,
if the count in row $i$ is $J$, the displacement is
$$
             3^{e_i+J-p}\sum_{a=p}^{r+1}\epsilon_a(4/3)^{a-p}.
$$
The next translation starts at least $8L$ steps later,
or the remaining block has that length. Except with
probability $O_\ell(m\exp(-c n/G^{1.6}))$ on any fixed
branch, all these prefix counts are within $n/G^{0.8}$
of half time by binomial tails. Thus both logarithmic
size and denominator exponent are $O(L/P)$. Given the
past, (3) bounds failure of agreement on all rows by
$O(\ell/\sqrt P)$. On success the two subtrees cancel
for every choice of later translations, since these
change both sites at the next cut by equal amounts
when counts agree. Bound the remaining terms by summing
over branches surviving every test, multiplying conditional
bounds in chronological order, and charge bad prefixes
separately. With $O(G^{0.7})$ bins this gives at most
$$
 O(G^{0.7}) C^m\left((C'\ell/\sqrt P)^m+
                        m\exp(-c n/G^{1.6})\right).
$$
Since $m=0.4\log_{10^6} G+O(1)$, choosing $P$ large
enough proves (11).

### Restart

Start at depths $D_i=D-e_i$, $\min e_i=0$, with common
uniform $a\bmod3^D$ and rows $r_{D_i}(a+b_i)$. Use the
parameters above with $n\asymp D$, $n\le D/10$. Write
$p_i$ for the counts through $n$. For the joint sites
and counts at $n+l$, $l=\lfloor D/5\rfloor$, we can
draw the actual count tuple at $n$, draw a fresh uniform
$a_*$ independently, and restart at date $n$ with
$$
        r_{D_i-p_i}(2^{-n}(a_*+b_i)),\qquad
        \text{count offset }p_i.                              \tag{12}
$$
Retain $a\bmod3^{D-K}$, read from $a_*$ in the simulation.
The error is $O_\ell(G^{-1/20})$ in total variation.
We do not retain the early counts as extra outputs.
Clearance by $n+l$ in either experiment costs exponentially
little, since a uniform numerator has a geometric tail
of ternary valuation.

Restrict each count to within $G^{1/20}\sqrt n$ of
$n/2$ at cost $O_\ell(\exp(-cG^{1/10}))$ by fair low
bits up to exponential error. Round each separately to
$p_i'$ using a deterministic mesh of size
$\lceil G^{-1/20}\sqrt n\rceil$. Cap the mesh at its
outer levels so there are $O(G^{1/10})$ values per row.
Write $a=B_0+3^{D-K}q$ in nonnegative digits. Split $q$
into bins of length $\lfloor3^K2^{-L_0/2}\rfloor$,
discarding end fragments and bins with possible jumps
of the row representatives. This costs
$O_\ell((1+3^{n/G})2^{-L_0/2})$. On each kept bin the
rows are $3^{e_i}(B_0/3^D+q/3^K)+I_i$ with fixed $I_i$.
Averaging a rounded tuple indicator in $q$ gives
multiplier $O(2^{-L_0/2})$ off zero and the band (11)
by the geometric sum. The low $n$ bits of $B_0/3^D$
are exponentially close to uniform. Parseval and (11)
therefore give mean absolute error $O_{a,\ell}(G^{-a})$
from the fair average for any $a$. Sum over rounded
tuples, then mix bins. The rounded vector and $B_0$
differ from the product of their marginals by
$O_\ell(G^{-1})$ in total variation.

To justify this rounding **before** summing over tuples,
take one row and condition on the low $n$ bits of its
positive numerator $A_i=A_{i,0}+2^n u$. Replace its
date-$n$ site by the positive representative of
$2^{-n}A_i\bmod3^{D-K}$ divided by $3^{D_i-p_i'}$,
with offset $p_i'$. The two sites have forms
$$
 \frac{u+c}{3^{D_i-p_i}},\quad
 \frac{u+c'}{3^{D_i-p_i'}},\qquad
               c\equiv c'\pmod{3^{D-K}}.
$$
Indeed the shortcut numerator update modulo the remaining
denominator is division by two. Both counts are now fixed.
The range of $u$ has length $\asymp3^{D_i}/2^n$ and
splits into at most two constant-$c'$ intervals since
$3^K/2^n=o(1)$. Binary counting on the intervals costs
$O(2^{l+n}/3^{D_i})$ in total, even with a short piece.
Order the rows by count. The ratio of slopes is
$3^{|p_i-p_i'|}$ and the intercept has denominator
exponent at most $K-e_i-\max(p_i,p_i')=O(B)$ on the
retained range. The replacement is at most one. The
other height is at most $3^{p_i}2^{-n}+U_n$ and
$U_n>D^4$ costs $O(D^{-3})$ by its fair mean. Formula
(3) thus matches the sites and offset counts by $n+l$
at the claimed cost. Summing over rows suffices.

The modified experiment now uses just $B_0$ and the
rounded tuple. Separate them as above. To restore (12)
condition on the newly sampled exact tuple. Each full
numerator there is marginally uniform. Split its range
into consecutive intervals of length $3^{D-K}$ using
the retained representative. On these intervals the
same slope and denominator comparison applies with
heights at most one. This proves (12).

## 6. Restarting close to clearance

Allow depths $d_i=d-E_i$ with $E_i\ge0$, $\min E_i=0$,
and $0\le b_i<3^{d_i}$. Use a common uniform numerator
$a$ and starts $r_{d_i}(a+b_i)$. Take $w\le d/2$ with
$\max E_i+\sqrt d=o(w)$, $k=o(w)$, and $r=2(d-w)$.
On one fair stream put
$$
 P_i(t)=E_i+J_t(3^{E_i}U+b_i/3^{d_i}).
$$
At $r$ take a fresh common uniform $a_*\bmod3^d$, read
the low $k$ trits from it, and continue from
$$
              r_{d-P_i(r)}(2^{-r}(a_*+b_i)).                 \tag{13}
$$
Add $r$ to the dates. This gives the trits, dates, and
first integers in total variation up to $o(1)$, with any
convention for nonpositive remaining depths.

Indeed choose cuts with scales $w_t=d-t/2$ decreasing
from $d$ to $w$ geometrically. Use
$\lceil\ln(d/w)/0.03\rceil$ equal log steps, rounding
scales to integers.
The even block lengths $n$ are between $0.02w_t$ and
$0.08w_t$ eventually. Put $Q=\sqrt{w(\max E_i+\sqrt d)}$.
With probability $1-o(1)$ on the fair path all counts at
cuts deviate from half time by at most $Q$ and all
additive terms are at most $d^{10}$ by the maximal
inequality and first moments. Thus the maximum remaining
depth $D$ is $w_t+O(Q)$ and exponent differences are
at most $3Q$. Use (12) with $G=\min(n^{1/4},n/(4Q))$.
The errors sum to $O(w^{-1/80}+(Q/w)^{1/20})=o(1)$.
Before each comparison rotate the common base and shifts
by $2^{-t}$ and undo the rotation for the retained trits.
The comparison need only retain sites at $n+l$ for the
continuation, since earlier clearance is negligible.
Telescope laws by changing one block at a time with a
fresh grid at its start and the original continuation
after that block. This uses no comparison conditional on
a fixed trit observation or on later successes.

Here are the details coupling the successive block counts
to the fair counts. At a matched prefix write $p=\min P_i(t)$,
$e_i=P_i(t)-p$, and $U=z+2^tV$ with $0\le z<2^t$.
The current fair rows have the form
$$
 3^{e_i}B+A_i,\quad B=3^pV+\lfloor3^p2^{-t}z\rfloor,
 \qquad A_i\equiv r_{d-P_i(t)}(2^{-t}b_i)\pmod{\mathbb Z}.
$$
The congruence follows on clearing the dyadic denominator
by integrality at two, then reducing the numerator modulo
the ternary denominator. The normalized shift term
$3^{P_i(t)-E_i}2^{-t} b_i/3^{d_i}$ is at most one
on the retained prefixes, since a positive cut has
$t\gg d$. Thus $|A_i|\le3^{e_i}+1+d^{10}$.
The fresh grid gives $3^{e_i}B'+A_i'$ for
$B'=r_{d-p}(2^{-t}a_*)$, with the same fractional
intercept and integer correction of magnitude at most
$3^{e_i}+1$. Split at the jumps of all these corrections.
By binary counting the joint law of the interval and
the low $n$ bits of $B'$ costs at most
$O_\ell((1+3^{3Q})2^n/3^{d-p})$ in variation to replace
those bits independently by the uniform bits of $B$.
Then (3) compares each row by an integral displacement
of log size $O(1+Q+\log d)$ at cost $O(G^{-1/2})$.
This coupling uses just the fair bits through the new cut.
After failure continue the marginal experiments separately.
The summed errors vanish, proving (13).

### Widely separated depths

Suppose $\max E_i=o(d)$ and $|E_i-E_j|/\sqrt d\to\infty$
for each pair. With $k=o(d)$, the first integers and
dates centered at $2d_i$ and divided by $\sqrt{2d}$
are asymptotically independent $\omega$ marks and
standard normals, independent also of the retained trits.
We mean convergence against bounded Lipschitz tests of
dates with common bounds and arbitrary dependence on
marks and trits.

First compare marks at different depths by projecting
one uniform residue $v$. For $h\ge0$,
$$
 \Pr(W_{m+h}(v)\ne W_m(v))\ll(h+1)/\sqrt m.                   \tag{14}
$$
For adjacent depths the shallower input equals three
times the deeper minus zero, one, or two. Use (3) on
each third for $\lfloor m/4\rfloor$ steps and telescope.
For $h=o(m)$ we also have
$$
 \Pr(W_{m+h}(v)\ne W_m(2^{-2h}v))
                      \ll\sqrt{(1+h)/m}.                     \tag{15}
$$
Run $2h$ steps on the deeper input and condition on the
low $2h$ bits of its numerator. With count $p$ the new
site and the comparison site are $(u+c)/3^{m+h-p}$
and $(u+c')/3^m$ as in (12). Now the constants agree
modulo the **smaller** denominator. There are at most two
pieces since the quotient length is $3^m(3/4)^h+O(1)$.
Thus the ordered intercept is integral, with log size
$O(1+h)$ by the worst-case height. The mean of $|p-h|$
is $O(1+\sqrt h)$. Use (3) through $\lfloor m/4\rfloor$
steps, again with exponentially small total bit and
early clearance errors.

Hence if $\sqrt m=o(R)$ and $R=o(m)$,
$$
 \mathbb E\left\|
   R^{-1}\sum_{h=0}^{R-1}\delta_{W_{m+h}(v)}-\omega
                \right\|_{\rm TV}=o(1).                     \tag{16}
$$
Replace the marks by the even rotations in (15), average
each with its neighboring odd rotation by the adjacent
comparison of L15794, and apply L15794(b).

Apply (13) with $w=\lfloor\delta d\rfloor$ for small
fixed $\delta>0$. The predicted scaled dates
$-2(P_i(r)-E_i-r/2)/\sqrt{2d}$ tend jointly to independent
normals of variance $1-\delta$ by Section 1. The true
scaled dates in (13) differ by $O_P(\sqrt\delta)$ in
successive limits, since their remaining depths are
$\delta d+o_P(d)$. Here and below a single uniform grid
has duration $2n+O_P(\sqrt n)$ at depth $n$. For clarity,
iterate L15794(a) to a large fixed bottom depth. The
duration increments through these cuts are independent
in the simulation, each within $\exp(-\Omega(n^{0.32}))$
in variation of the sum of $j(n)$ independent positive
geometric gaps of mean two by counting low bits through
$t$. Their comparison errors sum to arbitrarily little
as the bottom increases. Their centered variance sums
to at most $2n$ in the geometric model, and the finitely
many bottom observations are tight.

Couple the fair counts to rounded independent normal
counts with errors $o_P(\sqrt d)$ by weak convergence,
independently of $a_*$. At fixed $\delta$, (14) lets us
use the resulting depths for the marks. Flatten their
independent weights within bins of length
$R=\lceil\delta^{1/4}\sqrt d\rceil$ at cost
$O_\ell(\delta^{1/4})$ by unimodality. Freeze the scaled
date predictors at the bin centers at comparable cost.
Given the bins and base the marks are now independent
draws from their empirical distributions. The product
error against $\omega$ is bounded by the sum of the
individual errors, averaged over the same base even for
trit-dependent tests. Each rotated shifted base is
uniform. Apply (16) in successive limits $d\to\infty$
then $\delta\downarrow0$. More explicitly truncate to
bounded centered normal coordinates and take any diagonal
violating this conclusion with $d$ sufficiently large
for each $\delta$. The bin starts satisfy $m\sim\delta d$,
$R/\sqrt m\to\infty$, $R=o(m)$, a contradiction.
This proves the stated convergence.

## 7. Matching blocks and testing polynomials

Return to equal depths. Exact repeats coincide identically.
On subsequences split the remaining pairs according to
$v=v_3(b_i-b_j)=O(\sqrt d)$ or $v/\sqrt d\to\infty$.
Use $D_t$ here for the fair count gap of a pair and
$\tau$ for its first counted meeting.

For the first type take $e=d-v$, $z=(b_i-b_j)/3^v$.
Equation (4) applies at $2d$. Choose $w/\sqrt d\to\infty$
slowly enough that $w=o(d)$, $w=o(v)$ for every second
type, and $|D_{2d}|/\sqrt w\to\infty$ in probability
for every first type. At $r=2(d-w)$ the first types
still have diverging normalized gaps because the change
over $2w$ steps is $O_P(\sqrt w)$.

For a second type use $t=2d-v$. With high probability
both counts exceed $d-v$ by then, by binomial concentration.
After ordering by count the affine intercept on the
remaining fair bits is integral. The term involving the
difference of shifts contains $3^{J_{\rm high}}$ and
thus has no ternary denominator, the word offsets are
dyadic, and the intercept is integral at two. The
normalized intercept size in (3) is polynomial in $d$
with high probability since the initial shift difference
has magnitude at most one after division by $3^d$,
$3^{J_t}2^{-t}\le1$ with high probability, and the
offsets have mean $t/4$. The same holds at $r$.

For $q\asymp v$ survival to $t+q$ thus has probability
$\mathbb E\operatorname{erf}(|D_t|/\sqrt q)+o(1)$,
by (3) on bounded ratios and the maximal gap inequality
on diverging ones. A counted meeting already present
gives zero to both terms. Use an infinite fair extension
to compare $r$, $2d$, and $r+\lfloor\sqrt{wv}\rfloor$.
The lengths from $t$ have ratios tending to one. On
$|D_r|\le L\sqrt w$ for fixed $L$, (3) bounds survival
over the extra steps by
$O((1+L\sqrt w+\sqrt{\log d})/(wv)^{1/4})=o(1)$
off negligible prefixes. Consequently
$$
 \Pr(r<\tau\le2d)=o(1),\quad
 \Pr(\tau>r,\ |D_r|\le L\sqrt w)=o(1).                        \tag{17}
$$

Use (13) and select one representative per block at $r$.
The remaining depths $m_i=d-P_i(r)$ are
$w+O_P(\sqrt d)$. Within a block both the depths and,
with high probability, the restarted numerators agree
since $v/w\to\infty$ for nonidentical rows there.
Between blocks the depths differ by much more than
$\sqrt w$ in probability by (17) and the first-type
bound. Their spread is $o_P(w)$ and $k=o(w)$.
The separated-depth conclusion applies conditionally
on the simulated prefix, in mean error. This follows by
taking subsequences with the depth conditions holding
almost surely. Center at $r+2m_i$ and scale by $\sqrt{2w}$.

The fair continuation instead produces date fluctuations
$-2(J_{2d}-J_r-w)$ about those same centers. The remaining
rows have slopes with exponent differences much larger
than $\sqrt w$ and $o_P(w)$ in magnitude after removing
their common power by an invertible change of variable.
Section 1 gives the same independent normal limit.
The partition persists up to negligible error. Dates
cannot tie between distinct blocks except with vanishing
probability by tightness and separation of centers.

Identify repeated variables within each block **before**
centering, scaling, and normalizing the polynomials.
An identically zero restriction has its constant truth
value. Normalize every other polynomial to unit coefficient
norm. On a fixed ball the Gaussian mass of $|P|\le\eta$
vanishes uniformly as $\eta\downarrow0$ by compactness
and the nullity of each nonzero polynomial's zero set.
Ramp the signs at this tolerance and truncate on a
larger ball to get Lipschitz envelopes of uniformly small
Gaussian integral gap, also for the bounded Boolean
combinations. The bounds are common across all choices
at individual trits. Arbitrary signed weights on the
discrete marks and trits cost at most the unsigned
envelope error. Taking their supremum proves (1).
The block comparison gives the asserted partition and
tie laws as well.

## 8. Averaging exact dates on two grids

We now prove (2). Use the cut sequence of (b), write
$j=j(n)$ and $n'=n-j$. Each transition uses L15794(a)
on the unrotated base, with absolute times $r$ updated
to $r+H$ by the sampled durations. Subtracting a common
minimum time rotates the base and all shifts by a common
power of two. Undo that rotation to read the retained
trits. Clip individual durations at $t$ from the cut
definition, at superpolynomially small cost.

Fix $b$, a trit precision $l$, and a common real test
$|f|\le1$. Lift functions at smaller depths by projection
of the same uniform residue. For any deterministic interval
$I$ of $R$ consecutive integers put
$$
 F_n(r)=f(a\bmod3^l,Z_n(r,b)),\qquad
 A_n(I)=R^{-1}\sum_{r\in I} F_n(r).
$$
For a later cut $n_0\to\infty$ and $l\le n_0/2$,
$$
 \|A_n(I)-A_{n_0}(I+2(n-n_0))\|_2
       \ll n_0^{-1/80}+n^{1/4}/\sqrt R.                       \tag{18}
$$
Here $f$ is fixed across the indices and both depths, but
the bound is uniform over such tests.

First take $R\le n^{0.60}$. Set
$K(p,q)=\mathbb E F_{n'}(p)F_{n'}(q)$. By the
absolute-date coupling of L15794, proof (2), changing
either index by one costs $O(1/\sqrt{n'})$ since the
base, including the trits, is common. L15794(a) gives
$$
 \mathbb E F_n(r)F_n(r')=
 \mathbb E K(r+H,r'+H')+O(n^{-1/40}).
$$
Unlike an estimate on the mark alone, we need a
replacement for **both** durations, independent in law
of $r,r'$. Take the pair
$$
              N=2j-S_j-T_j,\qquad N'=2j-S_j+T_j              \tag{19}
$$
where $S_j,T_j$ are independent sums of $j$ fair signs.
The entries may be dependent. Replacing $H,H'$ by (19)
in the last expectation costs
$O(n^{-1/40}+\exp(-c(r-r')^2/n))$.

Indeed put $a_*=|r-r'|$ and align the two processes as
in Sections 3 to 5 of the
[[theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/_proof|proof of L15794]].
The common translation $b$ is absorbed into the uniform
numerator for this duration law. The initial unaligned
count $p$ has $|2p-a_*|\le n^{0.34}$ off negligible
mass. The initial lead stays positive through $2j$
aligned steps outside the exponential error and negligible
mass by concentration and the martingale maximum bound.
For $a_*\le\sqrt n$ the allowed error is already bounded
below. By the move estimate there with radius
$\lceil n^{0.61}\rceil$, both agreement and disagreement
counts are $j+O(n^{0.915}\ln^2 n)$ on the good event
except for $O(n^{-2})$ further mass. Use independent sign
streams for agreements and disagreements as selected
before seeing each next bit. The two centered counts
multiplied by two in the aligned segment are the sum
and difference of the stopped walks. Freezing both at
$j$ costs $O(n^{0.465})$ outside negligible mass by walk
maxima on the deterministic bands. This uses unconditional
walk laws. Inverting to durations costs $O(n^{0.36})$
in centered counts on the marginal windows of length
$O(n^{0.66})$ about the end by binomial tails. The
earlier duration has the additional correction $a_*-2p$.
Thus the displacement is $O(n^{0.47})$ on the coupling,
with the same law (19) in either order by sign symmetry.
The coordinate estimate on $K$ proves the assertion.

For the cross term the same proof as the last comparison
in Section 3 of L15794 gives, for every $r,r'$,
$$
 \mathbb E F_n(r)F_{n'}(r'+2j)
    =\mathbb E K(r+H,r'+2j)+O(n^{-1/40}).
$$
In detail truncate the smaller-grid numerator to the
trits retained by the larger-grid restart after rotating
to the required phase. This can be done before and after
that restart at the cost of the marginal comparison.
The two smaller-grid sites agree with equal counts
before clearance except on that error, so the absolute
dates agree too. Restore the higher trits on the very
same new base. The marginal law of $H$ is fixed.

Average in independent uniform $r,r'\in I$. The exponential
error averages to $O(\sqrt n/R)$. Translating the uniform
square by fixed $(x,y)$ costs at most $(|x|+|y|)/R$ in
variation. Apply this to $(N-2j,N'-2j)$ and $(H-2j,0)$,
each with expected cost $O(\sqrt n/R)$. Both inner
products now agree with $\|A_{n'}(I+2j)\|_2^2$ within
$O(n^{-1/40}+\sqrt n/R)$. This proves the one-step
squared norm estimate. For longer intervals partition
into lengths between $n^{0.60}/3$ and $n^{0.60}$ and
take the triangle inequality. The extra squared cost
$O(n^{-0.10})$ fits the first term. Sum the norm errors
geometrically over cuts to obtain (18).

## 9. A centered test on a designated row

Use real tests, with complex ones following by expansion.
For one index $i$ put
$$
 \begin{aligned}
 P_i(A,t)&=\frac1s\sum_{v=0}^{s-1}
          f_i(A_0,Z_h(t+v-2h,b_i)),\\
 G_i(A,t,w)&=f_i(A_0,t,w)-P_i(A,t).
 \end{aligned}
$$
The second term uses all $h$ trits and is $2/s$-Lipschitz
in its date. At any cut $n$ with $h=o(n)$ we have
$$
 \left\|R^{-1}\sum_{r\in I} G_i(A,Z_n(r,b_i))\right\|_2
 \ll h^{-1/80}+\frac{n^{1/4}}{\sqrt R}+\frac sR+o(1),        \tag{20}
$$
using only the needed trits on this grid. Apply (18)
to the first term down to $h$ and to the second down
to a cut $h'\in[2h,3h]$, which exists by the cut ratio.
This second choice is necessary to retain $h$ trits.
At each fixed $r$ the argument of $P_i$ at the second
bottom is $r+2n+O_P(\sqrt{h'})$ by the one-row bound
of Section 6. Replace it by $r+2n$ at cost $o(1)$ in
second mean since $\sqrt{h'}=o(s)$ and the tests are
bounded. No conditioning on the trits is needed.
The result is the first bottom average with its interval
shifted by a uniform $v\in[0,s)$. The deterministic cost
is at most $2s/R$. This proves (20).

We will show
$$
 \mathbb E\,v(A)G_i(A,D_i,W_i)
                  \prod_{j\ne i}g_j(A,D_j,W_j)=o(1)           \tag{21}
$$
for arbitrary separate factors bounded by one. The
other factors here may depend arbitrarily on the full
$A$ and their own actual records. The designated $G_i$
retains its stated dependence through $A_0$ and $P_i$.
Integrating the independent $V_j$ of (b) changes
a replaced factor to $P_j(A,D_j)$, allowed among the
other factors. Telescoping (21) therefore gives (2).

## 10. Transferring the centered test

We specify the use of the proof of L15794(c). Its
conclusion on affine tests alone would be insufficient.
Choose $M\ge d^{0.496}$ with $M=o(\sqrt d)$ and
$$
          1+k+s^2+\max_{i<j}v_3(b_i-b_j)=o(M).
$$
Let $m$ be the first cut at most $M$. Work only with
simulated histories of durations and absolute times.
At each cut keep a fresh base, reading the trits at the
end. Restart errors down to $m$ sum to $O_\ell(m^{-1/40})$
on each fixed list with admissible spreads. We detail
the group argument to track the class of tests.

Use the nine depth bands
$d^{\beta-0.005}\le n\le d^{\beta+0.005}$ for
$\beta=0.95,0.90,\ldots,0.55$. Between replacements,
time differences are martingales with total conditional
variance $O(n)$ from depth $n$ by the fixed marginal
duration laws. Spread stays within the bound $p^{0.60}$
at subsequent cuts $p$ through the next band except
on negligible mass. Indeed the initial spread is at
most $d^{0.56}$, the spread after a replacement at $n$
is at most $n^{0.52}$ with high probability, and
$$
 \begin{aligned}
 0.60(0.945)&>0.56,\\
 0.60(\beta-0.055)&>0.52(\beta+0.005)
                       &&(\beta=0.95,\ldots,0.60),\\
 0.60(0.496)&>0.52(0.555).
 \end{aligned}
$$
The exceptional configurations are charged by mass.

At a deterministic interior cut $n$ of each band, split
the list into groups with time gaps $o_P(\sqrt n)$
within groups and much larger than $\sqrt n$ between
groups. As in L15794 this separation can be kept for
the next fixed $q$ cuts. In fact the expected number
of visits by a normalized gap to any fixed compact
subinterval $[\delta,K]\subset(0,\infty)$ in magnitude
is bounded. At such a visit the signed value in the
current direction stays above $\delta\sqrt n/2$ with
probability bounded below for the rest of this stretch
by the one-sided second moment bound stopped at the
first drop. After boundedly many cuts this puts it
above $K$ in normalized units. Retry on the first later
visit. Averaging over interior indices and using a
diagonal choice excludes intermediate gaps on the
fixed list and next $q$ cuts. A large gap cannot close
in this fixed stretch except on negligible mass by
the variance bound. A small one cannot become large
there by the same bound.

Select a representative per group, using $i$ in its
own group. Over the next $q$ cuts to $p\sim(5/6)^q n$,
use the separated duration coupling from L15794(c).
The representative totals can be replaced by independent
rounded normals of mean and variance $2(n-p)$ up to
$o_P(\sqrt n)$ errors for fixed $q$, in mean over the
incoming histories. This uses separation before the
block, the pair clocks, and the joint sign limit.
Put each group at the representative's incoming time
plus its normal. The resulting time changes at $p$ are
$o_P(\sqrt p)$ for fixed $q$. Apply the absolute-date
bound of Section 8 **before** drawing the new common
base, so the exact outputs are unchanged except with
probability $o(1)$. Take $q$ growing sufficiently slowly
that these errors still vanish with $p/n\to0$ and
$n/p\le p^{0.01}$. In this use of the coupling the
normals are independent of the incoming history. No
conditioning on a future success is made.

Given that history and the new base, average over the
independent group rotations. All outside averages have
modulus at most one. For a branch of subprobability
mass $b$, let $F$ be the entire designated group product.
Cauchy-Schwarz bounds the squared absolute integral by
$$
              b\int|\mathbb E(F\mid\text{history, base})|^2
                =b\int F^{(1)}\overline{F^{(2)}} .
$$
Here only this group is copied. Both copies use the
same base and independent rotations. The first still
has the designated $G_i$. The other copy's corresponding
factor divided by two is bounded by one. This returns
the same test problem, at a bounded constant cost,
with one fewer band. The new spread is $O_P(\sqrt n)$,
hence within $p^{0.52}$ with high probability.
Repeated shifts in different copies are separated by
much more than $\sqrt p$ since $p/n\to0$. They stay
separated through the next stretch by the variance bound,
so no copied group itself contains repeats except on
negligible mass. There are only finitely many branches
and square roots for the fixed original list.

At $m$ the common phase, taken as one absolute time, has
a subprobability law on each branch dominated up to
$o(1)$ error mass by $\nu_d*\lambda$, where $\nu_d$
is the sum of $j(d)$ independent geometric gaps and
$\lambda$ has bounded mass. This is the marginal
majorant of L15794(c). The initial cut gives $\nu_d$
up to negligible error and translation. Ordinary
cuts convolve with the fixed marginal. Restricting a
history only decreases its mass, and each possible
representative then uses a fixed normal convolution.
The choices of representatives are finite and cut
locations deterministic on each branch. This bound
holds after integrating histories.

For fixed $q$ take further cuts to $n\sim(5/6)^q m$.
Use the final rotation coupling of L15794(c) before
drawing the last fresh base. We recall precisely which
part is needed. For distinct shifts the valuations are
$o(m)$. For repeated shifts the relative times remain
separated on the square-root scale. The arithmetic
window argument in Sections 6 to 9 there controls the mean coupling error
for the distinct pairs on any interval of phases of
length $L$ with $L/m\to\infty$, with supremum over
the allowed relative delays inside the average. Their
size $m^{0.60}$ and $O_P(\sqrt m)$ further fluctuations
fit fixed multiples of the bound at exponent $0.60$
through each fixed number of cuts.
Common deterministic advances can be absorbed into the
phase origin. The separated pair clocks handle repeats.
Use $L=\lfloor\sqrt{m\sqrt d}\rfloor$ since smoothing
$\nu_d$ by this interval costs $O(L/\sqrt d)=o(1)$ by
unimodality and the largest atom bound. The majorant
then gives vanishing error on each integrated branch.
Thus the joint sign argument in that coupling replaces
the duration totals by independent rounded normals of
mean and variance $2(m-n)$ with $o_P(\sqrt m)$ error.
For fixed $q$ the absolute-date bound at $n$ again
allows this replacement for the actual exact observations.
All $k=o(m)$ retained trits are available.

Conditioning on history and the last base, average the
independent rotations and bound the other factors by one.
Flatten the designated normal on intervals of length
$R=\lfloor(mn)^{1/4}\rfloor$ at variation cost
$O(R/\sqrt{m-n})$ by unimodality. Each bin location
is fixed independently of the last base, so (20)
bounds the mean absolute designated average after base
integration. At fixed $q$ we have $s=o(\sqrt m)$ and
$h=o(n)$. Sending $d$ to infinity and then $q$ to
infinity makes both $R/\sqrt{m-n}$ and
$n^{1/4}/\sqrt R$ tend to zero. This proves (21) at
the last depth, and hence throughout by the finite
copy argument.

Finally, for equality of row outputs take a spanning
tree on the rows. Assign independent fair signs to
each edge and each possible output. In each factor
multiply the incident signs at that row's output and
require its eligibility. Averaging the product leaves
exactly the desired indicator. Only finitely many
signs are needed at any fixed depth. The uniform error
in (2) survives the averaging. This concludes (b).
