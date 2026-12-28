---
name: theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof
desc: |
  Compare two translates at many scales to bound the longest
  holds. Count moves only on active dates. Read the translation
  backwards from the active words and apply reflection at a
  fixed deadline.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]].
All logarithms are binary. Put $\theta=\log 3$ and
$\gamma=1-\theta/2$. Take $T(2x)=x,\ T(2x+1)=3x+2$ on the
binary integers, $x$ Haar, $g=(d,q)$ acting by $3^d x+q$.
Write $X_t=T^tx$, $Y_t=T^t(gx)$ and $a_t,b_t$ for the numbers of
odd inputs before $t$ in these two rows. Put $D_t=d+b_t-a_t$.
We use the metric $\psi(gh^{-1})$ of
[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]],
where $\psi(g)=\lim_t\mathbb E|D_t|$ and $L(q)=\psi(0,q)$.
Write $\tau$ for the first simultaneous equality of the sites
and vanishing of $D_t$.

## 1. Restarting the pair

For a parity word $w$ of length $t$ with ones at
$0\le i_1<\cdots<i_j<t$ we have
$$
 T^tz=3^j2^{-t}z+U_w,\qquad
 P_w=2^t U_w=\sum_{l=1}^j 2^{i_l}3^{j-l}.
 \tag{1}
$$
Induction gives $0\le P_w\le3^t-2^t$. At fixed $j$, $P_w$
determines $w$ by successively removing the term of smallest
binary valuation. Either track at date $t$, conditional on
$x\bmod 2^t$, is an affine function of the unread bits with
odd slope. This proves both the bijection of words with starting
residues and the fair independent parity law within each row.
On a fresh row $\mathbb E U_w=t/4$, since appending parity $e$
replaces $U$ by $(3^eU+e)/2$.

The prefix tells us whether the next parities differ. At a
difference the gap **moves** by a fresh fair sign. Otherwise it
holds. A date $t$ is **active** if $D_t\ne0$ or a move occurs at
$t$. Write $Q_t,A_t$ for the numbers of moves and active dates
strictly before $t$. Use one sequence of fair signs for moves
and independent fair bits for holds, so $D_t=d+S_{Q_t}$ for an
ordinary simple walk $S$ starting at zero. This construction
also supplies unused signs after coalescence.

At a prefix order the sites $V,W$ by decreasing adjusted count,
putting $Y$ first at ties. Write
$$
 j=|D_t|,\qquad V=3^j W+I,\qquad
 B_t=Y_t-3^{D_t}X_t
    =2^{-t}3^{b_t}q+U_Y-3^{D_t}U_X .
 \tag{2}
$$
Thus $I$ is $B_t$ or $-3^j B_t$. Both intercepts belong to
$\mathbb Z[1/3]$ by (1) and binary integrality. With $e,f$ the
parities of $V,W$, the new intercept before reordering is
$(3^e I+e-3^{j+e-f}f)/2$. An integral $I$ stays integral after
reordering, even if $j+e-f=-1$.

For $j>0$, at least $l$ holds require
$(3^j-1)W+I=0\bmod 2^l$. Repeated squaring gives
$v_2(3^j-1)\le 2+v_2(j)$, so the conditional probability is
at most $\min(1,2^{2+v_2(j)-l})$. The expected time through the
next move is at most $4+v_2(j)$. At $j=0$, $I=0$ means absorption
and otherwise there are exactly $v_2(I)$ holds before departure.

The drift of $|D_t|$ is the indicator of a departure from zero.
Thus $\psi(d,q)-|d|$ is the expected total number of departures.
At any prefix the remaining pair is fresh up to interchange.
The expected remaining $\psi$ at a deterministic date is the
original $\psi$ by the drift identity. At a stopping time it is
at most the original $\psi$, counting zero where the stop fails,
by truncation and Fatou's lemma.

We record a uniform estimate. For $d\ge0$ put
$H=|q|/(1+3^d)$ and $m=\max(0,-v_3(q))$, taking $m=0$ at zero.
Then
$$
 0\le\psi(d,q)-d\ll 1+\sqrt{\log(2+H)}+\sqrt m .
 \tag{3}
$$
To see this put $G_t=\sqrt{|I|/(1+3^j)}$. Normalization removes
the effect of reordering. For the homogeneous part the squared
multiplier is $3^e(1+3^j)/(2(1+3^{j+e-f}))$. In the case of
equal parities its two values are $1/2,3/2$. Otherwise they are
$3(1+z)/(2(1+3z))$ and $3(1+z)/(2(3+z))$ at $z=3^j\ge1$.
Their mean is at most one and equality of the roots requires
$z=1$, where both squares are $3/4$. By continuity up to infinity,
the mean multiplier in either case is bounded by an absolute
$\kappa<1$. The additive part contributes at most one. Hence
$$
 \mathbb E(G_{t+1}\mid x\bmod 2^t)\le\kappa G_t+1 .
 \tag{4}
$$

First take $q$ integral. Stop at $\nu=\min(n,\tau)$. Let
$N_i,M_i$ be expected numbers of dates and moves respectively
from level $i$ before $\nu$. Applying the drift identity at
level $i$ gives
$$
 M_i=\mathbb E|D_\nu-i|-|d-i|\le M_0+2|i|,\qquad
 N_i\le(1+M_i)(4+v_2(|i|))\quad(i\ne0).
$$
For the second inequality charge a whole wait to each entry.
Choose $\kappa<r<1$. The expected next $r^{|D|}G$ is bounded
by $r^{|D_t|-1}(\kappa G_t+1)$. Summing the drift up to $\nu$
and using $M_0\le N_0$ gives
$$
 \mathbb E\sum_{t<\nu}r^{|D_t|}G_t
 \ll G_0+\sum_i r^{|i|}N_i\ll G_0+1+N_0.
$$

At ties with $G_t\le K$ and $I\ne0$ there is a positive chance
depending only on $K$ of coalescence within bounded time. For
even $I$ take both sites even. For odd $|I|>1$ choose $(V,W)$
congruent to $(2,1)$ modulo four if $I=1\bmod 4$ and $(1,2)$
otherwise. In two steps the gap is zero and the difference is
$(3I+1)/4$ or $(3I-1)/4$ respectively, smaller in magnitude.
The sites $8z+5,8z+4$ reach $3z+2$ in three steps with one
odd input each, which handles both signs at unit difference.
The finitely many small intercepts therefore admit a common
trial length and success probability. Starting a trial at
the first available such tie after the last trial bounds the
expected number of these ties by $O_K(1)$, by a geometric sum.
The other ties contribute $O((G_0+1+N_0)/K)$. Absorb this last
$N_0$ term with $K$ large and let $n\to\infty$. We have bounded
the expected departures by $O(1+G_0)$. Run first for
$t=O(1+\log(2+H))$ steps chosen to make $\mathbb E G_t$ bounded
by (4). Restart and use $\mathbb E|D_t-d|\le\sqrt t$ to obtain
(3) for $m=0$.

In the general case wait for $m$ odd steps of $Y$. The duration
$l$ has mean $2m$ and an exponential tail for fixed $m$. Formula
(2) clears the denominator after ordering. The normalized absolute
intercept is at most $2^{O(1+l)}(1+H)$ by (1), since
$D_l\ge d-l$. Apply the integral bound at $l$, Jensen's inequality,
and $\mathbb E|D_l-d|^2\le 2m$ by stopped second moments. Here
restart gives equality by first stopping at $l\wedge n$, since
the unaccounted contribution to $\mathbb E|D_n|$ is bounded by
$(|d|+n)\Pr(l>n)$ and conditional absolute means converge
monotonically on the stopped part. This proves (3). Negative
degrees can always be treated by inversion, which exchanges
the two tracks in law.

## 2. Active dates before agreement

Write $M=Q_\tau,\ A=A_\tau,\ P=\psi(d,q)$. Coalescence is almost
sure by L14682. Alternatively, without absorption the wait bounds
give infinitely many moves and recurrence would give infinitely
many departures, a null event by (3). We claim
$$
 \Pr(M\ge m)\ll\sqrt{1+P}\,m^{-1/4},\qquad
 \Pr(A\ge(1+P)^2v)\ll v^{-1/5}\quad(m,v\ge1).
 \tag{5}
$$
At move $m$ or absorption, whichever is earlier, stopped restart
and $\psi\ge|D|$ give
$\mathbb E(|d+S_m|\mathbf1_{M\ge m})\le P$. Split at
$m^{1/4}\sqrt{1+P}$ and use the $O(m^{-1/2})$ walk atom bound.

The expected active duration through this stop is $O(m)$ when
$m\ge(1+|d|)^2$. Indeed after $i$ moves allow the full wait
at $d+S_i$ even after dropping the requirement that it be
reached. At zero count only the departure. By unimodality,
$$
 \Pr(2^a\mid d+S_i,\ d+S_i\ne0)
 \ll 2^{-a}+(i+1)^{-1/2}\qquad(a\ge1).
$$
On each side of the mode, charge each divisible value except
the closest to the preceding $2^{a-1}$ lattice points towards
the mode, including itself. Sum to $\log(2+|d|+m)$ and over
$i<m$. This proves the duration bound. Take
$m=\lceil(1+P)^2v^{4/5}\rceil$ and use Markov's inequality.
Integration of (5) gives
$$
 \mathbb E\log(1+A)\le 2\log(1+P)+O(1).
 \tag{6}
$$

We will also use that a fresh excursion starting with a departure
lasts more than $n$ dates with conditional probability
$O(n^{-1/2})$, uniformly in the prefix. From absolute level one
the walk reaches $h=\lceil\sqrt n\rceil$ before zero with
probability $1/h$. Before hitting either boundary the expected
visits to each $i$ are at most two. Indeed the chance to reach $i$
is $1/i$ and the chance to exit before returning is at least
$1/(2i)$. Summing the mean waits costs $O(h)$, which suffices
by Markov's inequality.

## 3. Packing at many scales

Let $q$ be odd in $\mathbb Z[1/3]$. For any interval $\mathcal I$
of $R$ consecutive integers with $R$ a large power of two,
$$
 R^{-1}\sum_{B\in\mathcal I}L(3^Bq)\gg(R/\log R)^{1/24}.
 \tag{7}
$$
Use the same $x$ for all $y_B=x+3^Bq$ and write
$C_B(t)=P_{y_B}-P_x$ for the difference of prefix numerators
through date $t$. At ties,
$$
 2^t(T^ty_B-T^tx)=3^{B+J_t(x)}q+C_B(t).
$$
Here $J_t$ counts odd inputs before $t$. With probability
$1-O(R^{-2})$ all offsets through $R$ on all rows are at most
$R^6$ by their means. Also all intervals on the $x$ row in
$[0,R)$ of length at least $C\log R$ have at most $0.53$ of
their inputs odd, with the same error by binomial tails and a
union bound for large $C$.

On this event, if rows $B,B+l$ have been inactive throughout
$[t-12l,t)$ with $l\ge C\log R$ and $t\le R$, then
$$
 C_{B+l}(t)=3^l C_B(t).
 \tag{8}
$$
Their difference in (8) is an integer divisible by $2^t$ by the
tie formula. The normalized numerator differences contracted
over the common suffix by a factor at most $2^{-1.8l}$ since
$1-0.53\theta>0.15$. Thus the absolute difference divided by
$2^t$ is at most $2R^6(1+3^l)2^{-1.8l}<1$. Equation (8) holds
at zero as well.

If $t$ is active on either row and $t+28l<R$, one row has
two active dates at distance at least $l$ within $28l$ of $t$.
Suppose the contrary. On each row the activity there fits
inside $l$ consecutive dates. When $t\ge28l$, the row active
at $t$ has no activity in the first $27l$ dates of the interval.
Deleting the other row's cluster leaves a common inactive stretch
of at least $13l$ dates. Let $u$ be just after that stretch, or
zero if $t<28l$. Both gaps are zero at $u$, with site differences
in ratio $3^l$ by (8). Their equal binary valuations force the
first activity after or at $u$ to be a simultaneous departure at
some $p\le t$. Now both are inactive from $p+l$ through $t+28l$.
Applying (8) at $t+28l+1$ and cancelling the common suffix gives
(8) at $p+l$. It holds at $p$ by forward propagation from $u$.
On $[p,p+l)$ all three odd counts are equal because both endpoints
are ties. Subtracting the starting contributions, the two local
numerator differences satisfy $c'=3^lc$. Both are odd by the
first parities, and both magnitudes are below $3^l$ by (1).
This is impossible.

Start with spacing $r=R$ and horizon $H=0$. Let $N_B$ be the
largest number of $r$-separated active dates for $y_B$ in $[0,H]$.
Every row is active at zero. Refine to $l=r/64$, increasing
$H$ by $32l$, while $l\ge C\log R$. The horizon never exceeds
$32R/63$. Pair indices by toggling the bit of value $l$ in
$B-\min\mathcal I$. For a pair with old packing sizes $a,b$,
use optimal packings and center intervals of radius $28l$ on
the larger packing. Even the intervals of radius $29l$ are
disjoint. In each choose one row with two separated dates as
above, delete at most one old center on that row within $29l$
of the center, and insert the two dates. They are separated
by at least $l$ from retained dates and other insertions. The
new optimum sizes satisfy
$$
 a'\ge a,\quad b'\ge b,\quad a'+b'\ge a+b+\max(a,b),
 \quad a'b'\ge 2ab .
$$
So the mean $\log N_B$ gains at least half a bit per refinement.
There are $(\log R-\log\log R)/6-O(1)$ refinements. After taking
expectations the discarded event costs $o(1)$ in this lower bound.
Since $N_B\le A$ on the respective rows, (6) and $L\ge1$ give
$2R^{-1}\sum_B\log L(3^B q)\ge(\log(R/\log R))/12-O(1)$.
Jensen's inequality gives (7).

At a nonabsorbed tie of difference $I=2^wq$ with $q$ odd, the
next $w$ holds leave difference $3^Bq$ for
$B\sim\mathrm{Bin}(w,1/2)$. In particular
$$
 L(I)=\mathbb E L(3^B q)\gg (w/\log^2 w)^{1/48}
 \quad\text{for large }w .
 \tag{9}
$$
Apply (7) on a central interval of dyadic length comparable to
$\sqrt w$, where Stirling's formula bounds each mass below by a
multiple of $1/\sqrt w$.

Write $h(I)$ for the logarithm of the larger of the absolute
numerator and positive denominator in lowest terms. For $I\ne0$
coalescence at $t$ would express $I$ as a difference of prefix
numerators divided by $3^{J_t(x)}$. Thus $h(I)\le\theta t$.
Take $h=h(I)$ large. With probability at least $1/2$ we have
$A\le K L(I)^2$ and at most $K L(I)$ departures for a large
absolute $K$, by (5) and the mean. If $K L(I)^2<h/8$, the first
$\lfloor h/2\rfloor$ dates include at least $h/4$ inactive ones
in at most $K L(I)+1$ runs. Stop at the first tie up to that
horizon with nonzero difference of binary valuation at least
$c h/L(I)$ for small absolute $c$. This is detectable at the
tie and succeeds with probability at least $1/2$. By stopped
restart and (9),
$L(I)\gg(h/(L(I)\log^2 h))^{1/48}$. Including the other case
and bounded heights gives
$$
 L(I)\gg (h(I)/\log^2(2+h(I)))^{1/49}\qquad(I\ne0).
 \tag{10}
$$
The metric inequality $L(q)\le\psi(d,q)+|d|\psi(1,0)$ follows
by composing on the right with $(d,0)^{-1}$. Since $|d|\le\psi$,
every ball is finite.

## 4. The fraction of moves

For fixed $C,K>0$, uniformly for $|d|\le CR$ and arbitrary $q$,
$$
 \max_{t\le R^K,\ A_t\le CR^2}|Q_t-A_t/2|=o_{\Pr}(R^2).
 \tag{11}
$$
Invert to make $d\ge0$, enlarge $K$ past three, and put
$N=\lceil R^K\rceil$. Lift $q$ to any integer equal to it modulo
$2^N$. This preserves both words and all move and activity decisions
before $N$, though absorption can change. Use $x$ uniform in $[0,2^N)\cap\mathbb Z$. With probability
$1-o(1)$ all prefix offsets on both rows are at most $N^4$
by their means. At every $t\ge R^{5/4}$ through $N$, both counts
differ from $t/2$ by at most $t/32$ with the same error by binomial
tails. Thus $j=|D_t|\le t/8$ eventually.

Put $k=\lceil R^{1/4}\rceil$. We show that with probability
$1-o(1)$ every full length $k$ block starting at such a $t$ with
$j\ge2k$ has move fraction within $k^{-1/4}$ of half.
Fix $t$, the two counts, and their order, imposing these bounds
only at $t$. The integral ordered intercept $I$ lies in an
interval of length at most $2N^4(1+3^j)$ by (2), with arbitrary
center. For a specified $I=i$ the prefix numerator leading to
the higher site $V$ satisfies
$$
 P_V=2^t i \bmod 3^j ,
$$
because the starts are integral and the higher row has at
least $j$ odd inputs. There are at most $1+2^t N^4/3^j$ choices,
each fixing a word at the given count. Thus the **joint**
probability of these restrictions and $I=i$ is
$O(N^4 3^{-j})$, since $3^j\le2^t$.

Given the prefix, the conditional probability of a bad block
depends only on $i,j$ by freshness of $W$. Averaging $i$ over
$3^j$ consecutive integers makes $(V,W)\bmod 2^k$ within
$2^k3^{-j}$ in total variation of independent uniforms.
In the independent case the number of moves has law
$\mathrm{Bin}(k,1/2)$. Thus the average bad probability is at
most $2\exp(-2\sqrt k)+2^k3^{-j}$. Cover the interval of possible
intercepts with $O(N^4)$ such blocks of integers. The joint
atom bound costs only another polynomial factor, even summing
over dates, counts, and orders. This proves the assertion.

Stop at $N$ or after $\lceil CR^2\rceil$ active dates. The
expected active dates before stopping with $|D_t|\le3k$ number
$O(kR)$. Indeed the walk through $\lceil CR^2\rceil$ moves visits
each level $O(R)$ times in expectation by the atom bound, and
$\sum_{i\le3k}(4+v_2(i))=O(k)$ for positive $i$. At zero count
only departures. After the initial $\lceil R^{5/4}\rceil$ dates,
scan by single dates at $|D_t|<2k$ and by whole blocks otherwise.
These blocks are entirely active. At any cutoff allow one partial
block. The discrepancy is at most the initial duration, the
small-level activity, $k^{-1/4}\lceil CR^2\rceil$, and one
block length added together, outside probability $o(1)$.
Subsequent inactive dates do not change it. This proves (11).

For $Z$ standard normal write $G(u,t)=\mathbb E|u+\sqrt{t/2}Z|$.
For $0\le u<1$ there is a unique $s(u)>0$ with $G(u,s(u))=1$
by strict increase in the variance, from conditioning on a
Gaussian increment. Set $s(1)=0$. The function decreases in
$u$ and $s(0)=\pi$.

Suppose $|d|/R\to u\in[0,1]$ and $P\le R$. For any fixed
$t>s(u)$ we have, with probability bounded below away from zero,
$$
 \tau\le R^{63},\qquad A\le tR^2,\qquad
 \#\{\text{departures from zero}\}\le R^{5/4}.
 \tag{12}
$$
Indeed, stopping at the first unabsorbed tie with valuation at
least $R^{60}$ costs probability $o(1)$ by (9) and stopped restart.
The departure bound and $A\le R^3$ hold outside probability
$o(1)$ by the mean and (5). Every inactive run before absorption
ends at a departure. This gives the calendar bound with probability
$1-o(1)$. Pick $s(u)<t'<t$ and $m=\lfloor t'R^2/2\rfloor$.
By the central limit theorem and bounded second moments after
scaling, $\mathbb E|d+S_m|/R\to G(u,t')>1$. The contribution
from $M\ge m$ is at most one by the stopped inequality in
Section 2. Cauchy–Schwarz gives a fixed positive lower bound
on $\Pr(M<m)$. On this event reaching $\lfloor tR^2\rfloor$
active dates by the cutoff contradicts (11) except with probability
$o(1)$. This proves (12).

## 5. Reading the translation backwards

Fix $d$ and suppose every translation counted has a probability
bounded below of satisfying (12). The same argument works with
any polynomial calendar cutoff, and with an endpoint $m$ in
place of $\tau$ if the exact $D_m,B_m$ can also be specified
in $o(R^2)$ bits. Use the restriction
$$
 |q|\le 2^{aR^2},\qquad 3^{\lfloor bR^2\rfloor}q\in\mathbb Z ,
$$
omitting either for an infinite parameter. We show that the
logarithm of the count is at most
$$
 R^2\Phi(a,b,t)+o(R^2),\qquad
 \Phi(a,b,t)=\min(a,\gamma t)+\theta\min(b,t/2).
 \tag{13}
$$

Enlarge the calendar cutoff $N$ to at least $R$ if necessary.
On every subword of length $\ell$ with $j$ ones on either row
up to $N$, impose
$$
 |j-\ell/2|\le C_1\sqrt{\ell\log R},\qquad U_w\le N^5.
 \tag{14}
$$
The loss is $o(1)$ uniformly per translation, by the mean offset,
binomial tails, and a union bound with large fixed $C_1$. For any
finite collection a common $x$ therefore works for a positive
fraction by averaging. Bounds on these finite collections suffice.

Fix that $x$. Send the endpoint and the endpoints and $Y$ odd
counts of all maximal active intervals before it. There are at
most $1+R^{5/4}$ such intervals since each after the first starts
with a departure. All these integers are polynomially bounded,
so the record costs $o(R^2)$ bits. On inactive intervals use the
known $X$ word. Over active intervals of lengths $\ell$ and counts
$j$, put $A_*=\sum\ell\le tR^2$. By (14),
$$
 \sum |j-\ell/2|
 \ll\sqrt{(1+R^{5/4}) A_*\log R}=o(R^2).
$$
Sending all active words costs $A_*$ additional bits and recovers
$q$ by (2), given the terminal intercept, zero at coalescence.

For sharper counts work backwards. At an inactive interval undo
the known powers of three and two. For an active interval
$[v,v+\ell)$ with final gap $D$ use
$$
 2^\ell B_{v+\ell}=3^j B_v+P_Y-3^D P_X ,
 \tag{15}
$$
where the numerators use just that interval. The record already
gives every gap at an endpoint. In particular $D=0$ unless the
interval ends the record, and $D_v=0$ unless $v=0$. Specifying
$P_Y$ gives the preceding intercept, so ultimately gives $B_0=q$.

* Given the denominator restriction, send $q\bmod1$ in at most
  $\theta bR^2+O(1)$ bits. It gives $B_v\bmod1$ at every active
  start. At positive $v$ this follows because $2^vB_v-3^{b_v}q$
  is integral and multiplication by $2^v$ is invertible on
  $\mathbb Z[1/3]/\mathbb Z$. Thus (15) puts the **integer**
  $P_Y$ in one class modulo $3^j$, even at a nonzero terminal
  gap. By (14) there are at most $1+2^\ell N^5/3^j$ choices.
  Their total cost is at most
  $\sum\max(0,\ell-\theta j)+o(R^2)\le\gamma A_*+o(R^2)$.
* Given the real restriction, send $\lfloor q\rfloor$ in
  $aR^2+O(1)$ bits. By (2) each $B_v$ at an active start is
  within a polynomial distance of $2^{-v}3^{b_v}\lfloor q\rfloor$.
  Both offsets vanish at zero and elsewhere $D_v=0$. Also
  $-v+\theta b_v\le-\gamma v+C_1\theta\sqrt{v\log R}=O(\log R)$
  as an upper bound. Equation (15) therefore places $P_Y$ in
  an interval of length at most $3^j$ times a polynomial in $R$.
  The extra cost is at most
  $\theta\sum j+o(R^2)=(1-\gamma)A_*+o(R^2)$.

The original box costs $(a+\theta b)R^2+O(1)$ bits if both
parameters are finite. Taking the minimum of the four bounds
proves (13). In particular, sending a small terminal intercept
uses the same saving as coalescence. For an integer translation
the denominator of $B_m$ divides $3^{(-D_m)_+}$, so
$|D_m|+\log(2+|B_m|)=o(R^2)$ suffices.

## 6. Metric balls

For $|d|/R\to u\ge0$ finite and fixed $t_0>0$, we claim
$$
 \limsup_{R\to\infty}\ \sup_{\substack{|q|\le 2^{\gamma t_0R^2}\\
  3^{\lfloor t_0R^2/2\rfloor}q\in\mathbb Z}}
 \frac{\psi(d,q)}R\le G(u,t_0).
 \tag{16}
$$
Take $t>t_0$ and $n=\lfloor tR^2\rfloor$. Outside probability
$O(n^{-4})$, $|b_n-n/2|\le n^{2/3}$ and both prefix offsets are
at most $n^6$. Then (2) gives an integral ordered intercept,
because $b_n$ clears the denominator and reordering clears any
negative exponent of three on the $X$ term. Its normalized
magnitude is bounded by $2n^6+2^{-n+\theta b_n}|q|\le2n^6+1$.
On the exception the remaining distance is $O(n+R+1)$ by
(1)–(3), since the gap and the logarithmic height are of that
order at most. Thus by deterministic restart
$$
 \psi(d,q)\le\mathbb E|D_n|+O(\sqrt{\log(2+n)}).
$$

For $\epsilon>0$ put $m=\lceil(t/2+\epsilon)R^2\rceil$.
By (11) $Q_n\le m$ outside probability $o(1)$. Reveal the spare
hold bits at the start of the walk. Whether $Q_n\ge i$ is then
determined by the first $i-1$ signs. Thus $Q_n\wedge m$ is a
bounded stopping time for the walk. Cauchy–Schwarz and second
moments $O(R^2)$ give
$$
 \mathbb E|D_n|\le\mathbb E|d+S_{Q_n\wedge m}|+o(R)
                 \le\mathbb E|d+S_m|+o(R).
$$
Use the central limit theorem, then let $\epsilon\downarrow0$
and $t\downarrow t_0$ to prove (16).

For $u<1$, (16) puts the entire box in the ball for every
$t_0<s(u)$ positive and all sufficiently large $R$. Intersect
with the original restrictions. Counting multiples of
$3^{-\lfloor\min(b,t_0/2)R^2\rfloor}$ of magnitude at most
$2^{\min(a,\gamma t_0)R^2}$ and letting $t_0\uparrow s(u)$
gives the lower exponent. Equations (12)–(13) with $t\downarrow
s(u)$ give the matching upper exponent, also at $u=1$ after
adding one to the count. The largest degree slice has upper
exponent at most $\pi$ by taking a convergent subsequence of
$|d|/R$. There are at most $2R+1$ degrees and degree zero
attains this exponent. Its slices $b=0$ and $a=0$ give
$\pi\gamma$ and $\pi(1-\gamma)$ respectively. By
[[theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/_index|L14684 (a)]]
the squared cocycle norm is $\psi$, giving the norm-ball
assertion at radius $R$ by using metric radius $R^2$.

For $X\to\infty$ put $W_X=\sqrt{\log X/(\pi\gamma)}$.
For $0<v<1$ the count of positive $k$ with $L(k)\le vW_X$
has exponent $v^2$ in $X$, both with and without $k\le X$,
by the two integer slices and the symmetry $L(-k)=L(k)$.
Thus $\max_{1\le k\le X}L(k)\sim W_X$, using (16) at
$u=0,t_0=\pi$ for the upper bound. On any subset of cardinality
$X^{1-o(1)}$ the relative proportion with $L(k)/W_X$ outside
any fixed neighborhood of one tends to zero.

In particular, for every $\epsilon>0$ and integer $k\ne0$,
$$
 L(k)\le (1+\epsilon)\sqrt{\frac{\log|k|-\gamma v_2(k)}
                                    {\pi\gamma}}+O_\epsilon(1).
 \tag{17}
$$
Use the unadjusted upper bound for $3^B k/2^w$ in the equality
of (9) at $w=v_2(k)$. Jensen's inequality gives (17) since the
mean logarithm of its absolute value is $\log|k|-\gamma w$.
The coefficient is sharp even among odd integers by the subset
conclusion.

For the four-point defect put $s(x)=x+1$, $t(x)=3x$ here and
take $N=\lfloor R/3\rfloor$, $c=1/4$. Choose $k\le 2^{\gamma cN^2}$
positive attaining the maximum above. Use the ordered four points
$$
 \mathrm{id},\qquad t^{2N},\qquad t^N,\qquad s^k t^N.
$$
The first two and last two distances sum to at least
$(2+\sqrt{c/\pi}+o(1))N$. Each other pairing uses $(N,0)$
and one of $(N,k),(N,-3^Nk)$ as quotients up to inversion.
Their lengths are at most $N+O(1)$ by (3) for the former and
$(\sqrt{1+c/2}+o(1))N$ for the latter by (16) with scale $N$,
$t_0>c$ tending to $c$, and Cauchy–Schwarz. All points are
within $R$ of the identity by these estimates and (3).
The excess is at least
$(1+\sqrt{c/\pi}-\sqrt{1+c/2}+o(1))N$, a positive multiple
of $R$. The triangle inequality gives the upper order $O(R)$.

## 7. A fixed deadline

Write $p_n(d,q)=\Pr(\tau>n)$ and take $|d|/\sqrt n\to\lambda$
finite. Set
$$
 F_\lambda(t)=\mathbb E\operatorname{erf}
   \left(\frac{|\lambda+\sqrt{t/2}Z|}{\sqrt{1-t}}\right)
 \quad(0\le t<1),\qquad F_\lambda(1)=1.
$$
By reflection this is the probability of no zero on $[t,1]$
for Brownian motion with variance rate $1/2$ starting at
$\lambda$. It is continuous by the formula and strictly increasing
by positive probability of a zero between two distinct dates
and avoidance thereafter, using the Markov property and
reflection. Its initial value is $\operatorname{erf}(\lambda)$.
For $\lambda=0$ the absolute ratio of two independent standard
normals gives $F_0(t)=2\arcsin(\sqrt t)/\pi$.

We need an upper bound on the absolute gap even with arbitrary
holds at zero. For $v/n\to r\in[0,1]$ and any bounded uniformly
continuous even $f$ nondecreasing on $[0,\infty)$,
$$
 \limsup_n\sup_q\mathbb E f(D_v/\sqrt n)
 \le\mathbb E f(\lambda+\sqrt{r/2}Z).
 \tag{18}
$$
First convolve $f$ with a narrow centered Gaussian. This preserves
the monotonicity in absolute value since the mass of a centered
interval decreases with the magnitude of the displacement.
Keeping $f$ for the smoothed function, let
$$
 V(s,y)=\mathbb E f(y+\sqrt{(v/n-s)/2}Z),\qquad 0\le s\le v/n .
$$
Then $V_s=-V_{yy}/4$ and $V_{yy}(s,0)\ge0$. Smoothing bounds the
derivatives uniformly even at the endpoint. At $(i/n,D_i/\sqrt n)$
the conditional mean increment in one step is
$$
 \frac{2\Delta Q_i-1}{4n}V_{yy}+O(n^{-3/2}),
 \qquad\Delta Q_i=Q_{i+1}-Q_i.
$$
Replacing $1$ by $\Delta A_i$ gives an upper bound, because
$\Delta A_i=0$ only at zero. Divide the dates at
$\lfloor jv/m\rfloor$ for $0\le j\le m$. Freezing $V_{yy}$ at
the left endpoints costs $O(m^{-1/2}+n^{-1/2})$ in the expected
sum by $\mathbb E|D_i-D_j|\le\sqrt{i-j}$ for $i\ge j$. For fixed
$m$ the frozen terms sum to $o(1)$ in expectation by (11) at
$R=\sqrt n$ and boundedness after scaling. Let $m\to\infty$,
then remove the smoothing by uniform continuity. This proves (18).

For $0\le t_0<1$ we have
$$
 \limsup_n\sup_{\substack{|q|\le 2^{\gamma t_0 n}\\
    3^{\lfloor t_0n/2\rfloor}q\in\mathbb Z}}
 p_n(d,q)\le F_\lambda(t_0),\qquad
 \liminf_n\inf_q p_n(d,q)\ge\operatorname{erf}(\lambda).
 \tag{19}
$$
Take $t_0<r<1-\epsilon$ and write
$v=\lfloor rn\rfloor,\ w=\lfloor(1-\epsilon)n\rfloor$.
For the indicated box use the prefix estimates from (16)
simultaneously from $v$ through $n$. Outside probability $o(1)$
every tie in that interval has integral difference of magnitude
at most $5n^6$. Restart at the first tie in $[v,w]$ if present
and satisfying these bounds. The remaining distance is
$O(1+\sqrt{\log n})$ by (3) and the remaining active duration is
at most $n^{1/3}$ outside probability $o(1)$ by (5).
This restart used only the data at that tie. On the simultaneous
good event every subsequent inactive run before absorption up to
$n$ lasts $O(\log n)$ by integrality and the magnitude bound at
its start. Thus a tie in $[v,w]$ and survival through $n$ together
have probability $o(1)$.

If there is no tie throughout $[v,w]$ all dates up to $w$ from
$v$ are active. For $0<\delta<1-\epsilon-r$, (11) gives at least
$\lfloor(1-\epsilon-r-\delta)n/2\rfloor$ moves there outside
probability $o(1)$. The fresh walk from $D_v$ must avoid zero for
that many moves. From $h>0$ the avoidance probability for $m$
moves is $\Pr(-h<S_m\le h)$ by reflection. Hence by the uniform
normal approximation to the distribution function, the conditional
probability of walk avoidance given the prefix is
$$
 \operatorname{erf}\left(\frac{|D_v|}{\sqrt{n(1-\epsilon-r-\delta)}}\right)
 +o(1)
$$
uniformly in $D_v$. The containment used here does not condition
the walk on its clock. Apply (18), let $\delta,\epsilon\downarrow0$,
and then $r\downarrow t_0$. For the lower bound, (11) gives
$Q_n\le(1+\delta)n/2$ with error $o(1)$. Walk avoidance from $d$
through that many moves, rounded up, suffices up to this error.
Let $\delta\downarrow0$.

Fix $\operatorname{erf}(\lambda)<p<1$ and $t=F_\lambda^{-1}(p)$.
A single coalescence by $n$ determines $q$ from two finite words,
so the set with $p_n(d,q)\le p$ is finite. Take $t<t'<1$. If
$\tau\le n$ but $A>t'n$, then up to probability $o(1)$ the walk
from $d$ visits zero between move times $(t'-\epsilon)n/2$
and $(1+\epsilon)n/2$ by (11), rounding outwards. By the central
limit theorem at the first time and the same reflection formula
through the second, the visit probability tends, as $n\to\infty$
and then $\epsilon\downarrow0$, to $1-F_\lambda(t')<1-p$.
Thus every translation counted has probability bounded below of
$\tau\le n$ and $A\le t'n$. The expected number of departures
through $n$ is at most $\sqrt n$ by drift and second moments.
Impose at most $n^{5/8}$ departures with loss $o(1)$. Use (13)
at $R=\sqrt n$ with cutoff $n$ and let $t'\downarrow t$.
For the lower bound intersect the box in (19) for $t_0<t$
with the restrictions and let $t_0\uparrow t$. This gives the
stated exponent $\Phi(a,b,t)$.

At $d=0$ symmetry permits positive integers alone, giving the
exponent $\gamma\sin^2(\pi p/2)$ in base two per date.
For $n=\lfloor\log X/\gamma\rfloor$ the smaller of the separate
exponents bounds the joint count from above. Every positive
$k\le X^\alpha$ satisfies both tests eventually if
$\alpha<\min(v^2,\sin^2(\pi p/2))$, by (16) and (19) with
slightly enlarged boxes. This proves the joint assertion.
