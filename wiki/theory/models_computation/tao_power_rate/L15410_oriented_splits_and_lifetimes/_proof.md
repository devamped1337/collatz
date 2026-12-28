---
name: theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof
desc: |
  Exit from a small count gap separates the two possible signs.
  Mixed count levels control the total error over cuts. A bound
  for three distinct classes permits selection of just two rows.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof

***

This proves the fair assertions of
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]].
The [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/observations|integer observations]]
give the remaining assertions. Use the pair estimates of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]],
the fair tail of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
and the [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|fair exit estimates in L15409]].
The latter estimates precede the arithmetic argument and use
no Subspace Theorem.

## A signed pair

Start a fair pair $x,3^d x+q$ with integral $d\ge0,q$, second
count initially $d$. Write $D$ for second adjusted count minus
first, $\tau$ for the first simultaneous agreement in site and
adjusted count, $P=\psi(d,q)$ for the limiting mean of $|D|$,
and $P(a)$ for the remaining distance at date $a$. For ordered
intercept $I_a$ put $G_a=(|I_a|/(1+3^{|D_a|}))^{1/2}$.
Use time scale $N$ and space scale $W=\sqrt{N/2}$.

For a nonidentity pair with $\log(2+|q|)=o(N)$ and
$d=o(\sqrt N)$, condition on $\tau>t$, $t/N\to s\in(0,\infty)$.
The signed gap path divided by $W$ and the lifetime $\tau/N$
have asymptotic law
$$
 (\varepsilon M_s,\zeta),\qquad
 \Pr(\varepsilon=\pm1)=\frac{P\pm d}{2P},
$$
where the sign is independent of the meander and continuation
of the card. Include the sign at $t$ as a discrete coordinate.
As throughout, this means convergence in bounded Lipschitz
distance even where the probabilities on the right vary.

First suppose instead $d/W\to z>0$. Before the first tie
$\sigma$ every date is active. By the move clock of L15406,
the number of moves $Q_j$ is $j/2+o_{\Pr}(N)$ uniformly up to
the tie on each compact time interval. Write $D_j=d+S_{Q_j}$
using an unrestricted simple sign walk $S$.

For clarity, the linearly interpolated $S$ at times $uN/2$,
divided by $W$, converges on compact intervals to standard
Brownian motion. Independent disjoint increments give the
Gaussian finite-dimensional limits since
$\cos(\lambda/W)^{\lfloor uW^2\rfloor}\to e^{-u\lambda^2/2}$.
The fourth moment of a sum of $b$ signs is $3b^2-2b$. This gives
a fourth moment bound $C|u-v|^2$ for scaled increments, also
within one mesh unit by linear interpolation, splitting partial
units at mesh boundaries. On a fixed compact interval a union
bound on dyadic increments of length $2^{-j}$ exceeding
$2^{-j/8}$ now costs $O(2^{-j/2})$. Summing over finer levels
and chaining along dyadic approximations gives tightness and
the uniform modulus of continuity in probability. The same
argument works jointly for independent walks.

The first hit by the unrestricted walk of level $-d$ converges
on this time scale to the first zero of Brownian motion from
$z$. Indeed the limiting path stays positive on every earlier
compact interval and takes negative values arbitrarily soon
after the hit almost surely by reflection and fresh increments
at the hit. The first tie occurs at the calendar date of this
walk hit. Its scaled date is tight since $\sigma\le\tau$ and
L14401 gives, for every $u>0$,
$$
 \Pr(\tau>uN)\to\operatorname{erf}(z/\sqrt{2u}) .
$$
Here $P=d+o(\sqrt N)$ by the intercept estimate. Thus the clock
comparison through the tie suffices to replace the walk time by
the calendar time. The same display is the Brownian hitting-time
tail by reflection. The nonnegative delay $(\tau-\sigma)/N$
therefore tends to zero in probability. Indeed on a finite
mesh the two distribution functions differ by $o(1)$ at every
endpoint, then use tightness and decrease the mesh. At most one
move is read per date, so the modulus bound makes the change in
gap through this delay $o_{\Pr}(W)$. We have proved convergence
of the unconditioned path and lifetime to Brownian motion from
$z$ held at its first zero and its hitting time.

## Exit with a specified sign

Return to $d=o(\sqrt N)$, so $1\le P=o(\sqrt N)$. Fix small
$v>0$ and set $a=\lceil vW\rceil$. Wait
$l=\lceil C_0\log(2+|q|)\rceil=o(N)$ dates with $C_0$ large.
By the drift bound of L15406, $\mathbb E G_l\ll1$.
Discard histories with $|D_l|\ge a$. Their probability is
$o(P/a)$ and their mean remaining distance is $o(P)$.
In fact the chance of first reaching $\lceil a/2\rceil$ in
absolute value is at most $2P/a$ by stopping the nonnegative
distance martingale. From that hit the chance of a further
displacement of size $a/2-1$ by $l$ is $o(1)$ by the maximal
inequality and $l=o(a^2)$. Its expected absolute displacement
at the remaining time is $O(\sqrt l)=o(a)$. This proves both
bounds with $|D_l|$ in place of $P(l)$. The excess satisfies
$$
 0\le P(l)-|D_l|\ll1+\sqrt{\log(2+G_l^2)}
$$
and has bounded second moment, so Cauchy–Schwarz suffices.
The same hitting argument bounds the chance of ever reaching
$2a$ by $l$ by $o(P/a)$.

On the retained histories let $T$ be the date of first absorption
or absolute gap $a$ from $l$ on, using $T=l$ if already absorbed.
Write $E$ for retention. The fair exit estimates give
$$
 \mathbb E[(T-l)\mathbf1_E]\ll aP,\qquad
 \Pr(E,|D_T|=a)\le P/a.
$$
The stopped distance and signed gap have means $P+o(P)$ and
$d+o(P)$ on $E$, respectively. Indeed for each fixed starting
state their absolute values up to the stop are bounded by
$O(1+T+\log(2+|q|))$ by the word formula and the metric bound.
This is an integrable majorant on $E$, allowing removal of a
deterministic truncation. Summing the drift inequality gives
$\mathbb E[G_T\mathbf1_E]\ll1+aP$. At exits with $G_T\le N^5$
the excess over $a$ costs $O(\sqrt{\log N})$ per exit. The larger
values cost $o(1)$ in mean excess since
$\sqrt{\log(2+z^2)}\ll(1+z)^{1/2}$ and $aP=O(N)$. Thus the
total excess is $o(P)$ and the two exit masses are
$$
 \Pr(E,D_T=\pm a)=\frac{P\pm d}{2a}+o(P/a).
$$

Take $\delta=\sqrt v<s/2$. For survival through $t$ the histories
still waiting at $\delta N$ cost $O((v/\delta)P/\sqrt N)$ by the
mean wait bound. Exits with $G_T>N^5$ cost $o(P/\sqrt N)$.
Discarded preliminary histories also cost $o(P/\sqrt N)$ for
fixed $v$. At an earlier retained exit the log intercept is
$O(a+\log N)$ and the rescaled absolute starting height tends to
$v$. Apply the positive-start result, interchanging rows for a
negative exit. The remaining required duration on scale $N$ lies
between $s-\delta+o(1)$ and $s+o(1)$. The result is uniform
over these starting states and dates by subsequences.

## The conditional Brownian path

For Brownian motion from $v>0$ conditioned to stay positive
through $u$, the law up to $u$ is that of the radius $R$ of
three-dimensional Brownian motion from $(v,0,0)$ weighted by
$1/R(u)$ and normalized. Indeed let $\phi_t$ be the centered
normal density of variance $t$. Integrating the Gaussian
transition density over a sphere of radius $y$ from radius
$x>0$ gives
$$
 \frac{2\pi y^2}{(2\pi t)^{3/2}}
 \int_{-1}^1 e^{-(x^2+y^2-2xyb)/(2t)}\,db
 =\frac yx\big(\phi_t(y-x)-\phi_t(y+x)\big).
$$
The difference on the right is the one-dimensional killed
density by reflection. The ratios telescope. For $u\to s>0$
the reciprocal radii are uniformly integrable by bounded
Gaussian density in dimension three. Coupling by translation
as $v\downarrow0$ therefore gives the weighted radius from zero,
the Brownian meander to $s$. Its endpoint has density
$(y/s)e^{-y^2/(2s)}$ on $y>0$ by the same weighting. Append a
common independent Brownian motion from each terminal value
until zero and then hold there. Continuity of the hitting time
at the limiting path gives joint convergence of paths and
lifetimes. Dividing two reflection probabilities gives
$\Pr(\zeta>u)=\sqrt{s/u}$ for $u\ge s$.

Survival from the early exits costs a factor
$\operatorname{erf}(v/\sqrt{2u})+o(1)$, asymptotic to
$v\sqrt{2/(\pi s)}$ as first $N$ increases and then $v$ decreases.
Multiply the signed masses by this factor and divide by
$2P/\sqrt{\pi sN}\,(1+o(1))$ from L14401. This gives the
displayed sign weights with additive $o(1)$ errors. The
pre-exit time is at most $\delta$ on scale $N$, and the height
at most $2a/W$ up to negligible relative error. Both vanish in
the second limit. The modulus of continuity of the conditional
paths removes the time shift. The limit is strictly positive
in magnitude at $s$ almost surely, giving the discrete sign
assertion as well.

## The oriented cut weights

For the shifts of the card use $P_{ij}=L(|k_i-k_j|)$ for
$i\ne j$ and $P_*=\max_{i\ne j} P_{ij}$. Write $R_a$ for
the count range at $a$. For each pair with distance $P=P_{ij}$,
$$
 \begin{aligned}
 \mathbb E\max_{v\le a}|D_v|^2&\ll P\sqrt a\qquad (a\ge1),\\
 \mathbb E G_a&\ll1,\qquad \Pr(\tau>a)\ll P/\sqrt a,\qquad
 \mathbb E[P(a)-|D_a|]\ll P\sqrt{\log(2a)/a}\qquad (a\ge C_0h).
 \end{aligned}
$$
Indeed the second moment at $a$ is the expected number of moves
since the initial gap is zero. Up to absolute gap
$\lceil\sqrt a\rceil$ each level costs at most $2P$ expected
moves by the exit argument. After that hit the count costs at most
$a$ times its probability, at most $P\sqrt a$. Apply the
martingale maximal inequality in $L^2$. For $a\ge C_0h$ with
large absolute $C_0$, the intercept drift through half the
duration gives bounded expected $G$ there and at $a$. Apply
the integral exit bound for the remaining half, averaging the
remaining distance. On $G_a\le a^6$ the excess over $|D_a|$
vanishes on absorption and is $O(\sqrt{\log(2a)})$ otherwise.
The other values cost $O(a^{-3})$ by the bound on the mean of
$G_a$ and the square root majorant used at exit.

At a given date group the rows at each distinct count level.
Call a group mixed if its next parities include both values.
This is known before the fresh bit because all row slopes
in that bit are odd. For consecutive levels $u<v$ the cut with
upper side starting at $v$ has width $v-u$. Its width changes
by the minimum parity at $v$ minus the maximum parity at $u$,
possibly leaving width zero. The conditional mean loss is half
the number of those two groups that are mixed. Each new positive
cut splits a mixed group, with at most one such cut of width one
per group for either realization. Hence the sum over cuts of
absolute changes in conditional means is at most twice the number
of mixed groups. Each mixed group contains a pair departing from
zero. The expected future number of such departures for a pair
from date $a$ is $\mathbb E[P(a)-|D_a|]$ by the drift identity.
This proves convergence of the vector of expected widths in
$\ell^1$ for each family and the uniform estimate
$$
 \sum_A|\mathbb E\Delta_A(a)-c_A|
       \ll r^2P_*\sqrt{\log(2a)/a}\qquad(a\ge C_0h).
$$
The widths sum to $R_a$. In particular
$P_*\le C_I\le\sum_{i<j}P_{ij}$. For a pair the two sign weights
are equal since the signed gap has mean zero.

For any nonempty $S\subseteq I$ let
$H_S=\lim_a\mathbb E(\max_{i\in S}J_i(a)-a/2)$. This exists
by the submartingale inequality for the maximum of the centered
counts and the bounded expected range. For proper $D\subset I$,
$$
 \sum_{\varnothing\ne A\subseteq D}c_A=H_I-H_{I\setminus D}.
$$
Indeed the corresponding widths sum to the difference of the
two maxima before taking limits. Inclusion and exclusion recover
all the oriented coefficients.

## Three distinct classes

For any three indices and $a\ge C_2h$ with large absolute $C_2$,
$$
 \Pr(\text{three distinct }Z_i(a))
 \ll\frac{P_*}{\sqrt a}
     \left(\sqrt{h/a}+\left(\frac{\log(2a)}a\right)^{1/4}\right).
$$
First, from any nonzero pair gap $j$ the probability of avoiding
a tie for $n$ dates is $O(|j|/\sqrt n)$. For
$1\le|j|<b=\lceil\sqrt n\rceil$ stop at a tie or absolute gap
$b$. The stopped gap has fixed weak sign and hence mean absolute
value $|j|$ even at every truncated stop. Each level costs at
most $2|j|$ expected moves as in the exit argument, with the
summed wait bound giving expected duration $O(b|j|)$. The chance
of reaching $b$ first is at most $|j|/b$. The case $|j|\ge b$
is immediate.

For three strictly ordered counts let $p,q$ be successive gaps.
Their product killed at the first tie is a nonnegative
supermartingale. Both increments have zero conditional mean,
and their product is $-1$ when the middle row alone has its
parity, zero otherwise. No crossing occurs without a tie.
If $F(n)$ is the chance of no tie through $n$ further steps,
$u=\lfloor n/2\rfloor$, $n\ge2$, the pair bound and
Cauchy–Schwarz give
$$
 \begin{aligned}
 F(n)&\ll n^{-1/2}\mathbb E
 [\mathbf1_{\{\text{no tie through }u\}}\min(p_u,q_u)]\\
 &\le C n^{-1/2}\sqrt{pq F(u)} .
 \end{aligned}
$$
Since $u\ge n/3$, induction gives $F(n)\ll pq/n$ with an
absolute constant at least $\max(1,3C^2)$.

Take $b=\lceil C_0h+\sqrt{a\log(2a)}\rceil\le a/3$ by increasing
$C_2$. The probability of strict order throughout
$[b,\lfloor a/2\rfloor]$ is $O(P_*\sqrt b/a)$ by the product
bound and the pair second moments at $b$. Otherwise stop at
the first tie in this interval and choose a tied pair by a fixed
rule. For all three classes to be distinct at $a$ this pair must
have been unabsorbed at $b$. At the tie $G\le a^6$ outside
probability $O(a^{-5})$ by the mean bound summed over dates and
three pairs. The tie intercept then has log size $O(\log(2a))$,
so the conditional survival probability to $a$ from there is
$O(\sqrt{\log(2a)/a})$ by the fair translation bound. Multiply by
$O(P_*/\sqrt b)$ for the unabsorbed pair at $b$ and sum the three
possibilities. With the chosen $b$ this proves the display.

## Selecting the final two rows

Choose an integral date $l$ as follows.

* For bounded $r$ take $l=\lceil\sqrt{Nh}+N^{0.82}\rceil$.
  If $h=o(N/\log N)$ one may instead use
  $l=\lceil\sqrt{Nh/\log N}+N^{0.82}\rceil$.
* In the growing range take $l=\lceil N^{1-\eta/2}\rceil$.

In both ranges $h=o(l)$ and $l=o(N)$. Let $E$ be the event
of at least three distinct $Z_i(l)$ and put
$u_l=\sqrt{h/l}+(\log(2l)/l)^{1/4}$. A union bound over triples,
the pair maximal estimate summed over pairs and Cauchy–Schwarz
give
$$
 \Pr(E)\ll r^3P_*u_l/\sqrt l,\qquad
 \mathbb E[R_l\mathbf1_E]\ll r^{5/2}P_*\sqrt{u_l}.
$$
In particular for each fixed $s>0$,
$$
 \sum_{i<j}\Pr(E,\tau_{ij}>sN)=o(C_I/\sqrt N),
$$
where $\tau_{ij}$ is the pair agreement time. Indeed condition
at $l$. The fair exit bound on an unabsorbed pair is
$O_s((1+P(l))/\sqrt N+G_l/N)$ with $P(l)\ge1$.
Use $|D_l|\le R_l$, the mean excess estimate and
$$
 r^{9/2}\sqrt{u_l}
 +r^2\sqrt{\log(2l)/l}+r^2/\sqrt N=o(1).
$$
In the growing range $u_l\ll N^{-\eta/8}\log^{1/4}(2N)$, which
suffices. Also, for every fixed $b>0$,
$$
 \Pr(\max_{v\le l} R_v>b\sqrt N)
 \ll r^2 P_*\sqrt l/(b^2N)=o(C_I/\sqrt N).
$$
The mean range at $l$ on this event is $o(C_I)$ by bounding it
by the second moment of the maximum divided by $b\sqrt N$.
Both bounds hold for sufficiently slowly decreasing $b$.

On exactly two classes at $l$, select the least index of each
and order them by count, breaking ties by index. Write $d=R_l$
and $P'$ for the remaining pair distance. The expectation of
$P'-d$ restricted to this event is $o(C_I)$ by summing the
pair excess estimates. Thus $d=0$ costs $o(C_I)$ in mean
distance and $o(C_I/\sqrt N)$ in survival to any fixed positive
fraction of $N$ by the same exit bound. When $d>0$ let $A_l$
index the higher class. The vector
$$
 \left(\mathbb E[R_l\mathbf1_{\{\text{two classes},\ d>0,\ A_l=A\}}]\right)_A
$$
differs from $(c_A)_A$ by $o(C_I)$ in $\ell^1$ by convergence
of the cut widths and the bound for $\mathbb E[R_l\mathbf1_E]$.
For a fixed family this also identifies $c_A$ with the positive
gap coefficient on the two-class event alone. Summing the two
orientations gives the limiting mean remaining distance restricted
to that split by the vanishing excess estimate.

Restrict to $\max_{v\le l}R_v=o(\sqrt N)$ as above and impose
$G_l\le N^6$ on every pair. The latter costs $O(r^2N^{-6})$
in probability and $o(C_I)$ in mean range since $R_l\le l$.
The selected pair now has integral intercept of log size
$O(R_l+\log N)=o(N)$ and fresh fair bits. For $t/N\to s>0$
finite, L14401 gives conditional survival to $t$ from each
retained state with probability
$(1+o(1))2P'/\sqrt{\pi sN}$ uniformly. By the signed pair law
the reversed sign has weight $(P'-d)/(2P')+o(1)$ among these
survivors. Its integrated contribution is negligible. The two
classes repeat the pair path in the whole matrix after $l$,
with the appropriate signs and zeros, preserving its uniform
error. The initial path and time shift disappear by the maximum
bound and continuity. Thus the summed cut errors and single-pair
bounded Lipschitz convergence prove the joint fair assertion,
including the lifetime and discrete cut.
