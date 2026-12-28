---
name: theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_proof
desc: |
  Transfer visits with counts through the last observation.
  Bounded sites locate the lag on each clock. Two independent
  streams of signs give the count sum and the gap on survival.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|the arrival, lag and first meeting laws]].
Use the notation and either range of families in the statement.

## 1. Conditioning and the observation records

We spell out the inputs from [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]. On fair bits an initial
row has uniform low binary digits and the others use the same
digits with their prescribed shifts. Write $C_I$ for the
limiting fair mean of the range of the $r$ odd counts, with
the shifts fixed when defining this constant. It is at least
one. For each $t/N\to c>0$ including $c=\infty$, on the
integer octave we have
$$
 \Pr(\tau>t)\sim\frac{2C_I}{\sqrt{\pi\min(c,1)N}},\qquad
 \Pr(\tau=\infty)\sim\frac{2C_I}{\sqrt{\pi N}}.
$$
In particular $m<\tau<\infty$ costs $o(C_I/\sqrt N)$. Under
$\tau>m$ there are, up to relative error $o(1)$, two groups
already at $l$ and still apart at $m$, with distinct counts
at $m$. The endpoint gap divided by $W$ has the positive
Rayleigh limit. The log ratio of the corresponding sites,
divided by $\theta W$, differs from that gap by $o_{\Pr}(1)$.
This follows uniformly over rows from the path comparison.
Thus $\mathcal D_X\subseteq\{\tau>m\}$ loses relative
probability $o(1)$ as well. We can work throughout with
$\tau>m$ for the claims on permanent disagreement.

For clarity, the smaller choice of $l$ for bounded $r$ also
works in the
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof|selection argument]].
It has $l/h\to\infty$, $l\ge N^{0.82}$ and $l\log N=o(N)$.
For $u_l=\sqrt{h/l}+(\log(2l)/l)^{1/4}$ the errors there use
$$
 r^{9/2}\sqrt{u_l}+r^2\sqrt{\log(2l)/l}+r^2/\sqrt N
     +r^2\sqrt{l/N}=o(1).
$$
These still vanish. The spacing for the bounded-family
observations is unchanged.

Use the [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/observations|observation comparison]]
for the counts and affine relations at a grid with spacings
between $B^{0.79}$ and $2B^{0.80}$ ending at $m$. Include
$l$ as first observation in the bounded range. In the second
range keep the prefix through $l$, select the two representatives
then and start the subsequent observations at
$l+\lceil N^{1-\eta/4}\rceil$. On the retained event the
representatives stay the same up to order by persistence.
The comparison replaces these records by fair records followed
by the terminal experiment at $m$, with probability error
$O_A(B^{-A})$ for every fixed $A>0$. In particular such errors
are negligible relative to the survival probability. This
integer comparison and the label law use the finite-place
rational Subspace Theorem at infinity, $2$ and $3$.

For actual integers as well as fair records we may impose
$$
   |J_a(x+k_i)-a/2|\le B^{0.51}\qquad(0\le a\le m)
$$
on every row. The one-date comparison and binomial tails
give this outside probability smaller than any inverse power
of $B$, even after summation over rows and dates. For integers
the nonnegative offset then gives
$$
 T^a(x+k_i)\ge 2^{B-\gamma a-\theta B^{0.51}}
                   \ge 2^{B^{0.90}/2}\qquad(0\le a\le m).
$$
Thus none of the original rows has visited a fixed finite
set by $m$ on this event.

## 2. Bounded visits with the counts retained

On the fair records at $m$, write $U_i$ for the additive
offset in the shortcut iterate of row $i=+,-$. For any original
row $\mathbb E U_i=m/4$, by the recursion with an independent
fair next parity on that row. We may require $U_i\le B^{14}$
on all original rows at a cost $o(C_I/\sqrt N)$ by summation.
If $k$ is the shift of representative $i$, the real interval
for its site at $m$ is
$$
    2^{-m}3^{J_m(y_i)}([X,2X)+k)+U_i .
$$
Its length is $2^{w_i}$, where
$$
     w_i=B-\gamma m+\theta W b_i=B^{0.90}+O(B^{0.51}).
$$
The interval lies within fixed positive multiples of its
length since $k=o(X)$ and the offset is polynomially bounded.
In the terminal experiment the lower row is uniform among
the integers of its interval. The upper is $3^g$ times the
lower plus an integer, where $g=WR_X\le2B^{0.51}$. Write
$w=\min w_i$.

Apply the [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart|bounded visit estimate]]
with any fixed failure tolerance $\delta>0$. For the upper
row use the comparison in that proof. Adding an independent
uniform shift from $0$ through $3^g-1$ fills the interval
up to $O(2^{-w})$ endpoint error. The original upper site
has uniform low $\lfloor w/4\rfloor$ bits up to
$O(2^{\lfloor w/4\rfloor-w})$, by its odd slope. The fair
coupling of the original and perturbed sites therefore gives
identical sites and counts by that delay except on probability
$O(\sqrt{(1+g)/w})+o(1)=o(1)$. We use this only for the
upper marginal. The visits in the estimate are later than
the delay. Hence for some fixed $K_\delta$ the two rows
simultaneously have visits to $[1,K_\delta]$ at dates $a_i$
with counts $j_i$ satisfying
$$
 a_i=m+w_i/\gamma+O_\delta(B^{0.45}),\qquad
 j_i=J_m(y_i)+(a_i-m)/2+O_\delta(B^{0.45})
$$
except on conditional probability at most $2\delta+o(1)$.

Here is why these tests apply to the actual rows. At $m$ use
the record of counts, hence also $w_i$, together with the
list of visits to $[1,K_\delta]$ with their dates and counts
allowed by the observation comparison. These data determine
the existence of the displayed visits, including the two
inequalities with fixed constants. The last erasure there
takes at most $B^{0.70}$ steps, shorter than the delay
$\lfloor w/4\rfloor$ before any such visit. Earlier erasures finish
before the next record. In the growing case the initial
erasure after selection finishes before the first subsequent
observation. Thus no intervening parity history is requested.
The errors $2\delta+o(1)$ on retained terminal records are
multiplied by the fair survival mass before conditioning.
The observation error itself is $o(C_I/\sqrt N)$.
Substitution and $1+\theta/(2\gamma)=1/\gamma$ give
$$
       a_i=t_i^*+O_\delta(B^{0.45}),\qquad
       j_i=j_i^*+O_\delta(B^{0.45}).
$$

We can use the first visits to $[1,K]$ for **each fixed**
$K\ge K_\delta$. Indeed the accumulated nonnegative correction
to the log increments through $a_i$ is
$$
 \sum_{\substack{0\le v<a_i\\ z=T^v y_i\ \mathrm{odd}}}
       \log(1+1/(3z))
  = \log(T^{a_i}y_i)-\log y_i+a_i-\theta j_i
  = O_\delta(B^{0.45})+O(\log(2K)).
$$
Here $t_i^*-\theta j_i^*=\gamma N$ and $\log y_i=B+O(1)$.
Between any two fixed sites the duration, if attainable, is
bounded except for complete laps on a cycle. Over the finitely
many endpoint pairs up to $K$ take the largest first travel
time. Each possible complete lap has strictly positive
correction and there are only finitely many cycles meeting
$[1,K]$. Thus earlier visits cost $o(W)$ in both duration and
count relative to the chosen visit, with $K,\delta$ fixed.
This gives lower limit one as $K$ grows after $X$.

For the inner limit fix any $K$. Apply the same argument to
a larger fixed set $[1,L]$, $L\ge\max(K,K_\delta)$, at half
the error tolerance. From each site in this set the extra
time to the first visit to $[1,K]$, if finite, is bounded in
terms of $K,L$. Thus the probability in the first-visit
assertion differs from that of both rows ever hitting $[1,K]$
by at most $2\delta+o(1)$. The latter has a limit by the
first-visit labels of L15410. Send $\delta$ to zero to obtain
the inner limit for each fixed $K$.

On a cyclic row the remaining time from a bounded site to
the cycle is bounded in terms of $K$. If entry preceded the
visit, the same lap argument bounds the earlier time by
$o(W)$ since the visited site then lies on the cycle.
By the grid description in [[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_proof|the meeting proof]],
the ordinary entrance is at most one step earlier than the
ordinary date of the first shortcut cycle site. This proves
all three entrance estimates.

## 3. Lags at the two deadlines

The estimates $W|b_i|\le B^{0.51}$ and Section 2 place the
chosen visits strictly before $n_T,n_U$ on the respective
clocks, with room for any fixed additional duration, with
arbitrarily high probability. For definiteness, for each
fixed $K$ use the largest of the finitely many needed times
to an eventual cycle or to a chosen common site for two
intersecting paths starting in $[1,K]$. The ordinary dates
are obtained by adding the odd counts.

On a shared cycle the least extra durations of $+$ are its
travel times to the reference minus those of $-$ modulo the
two periods. By tightness one may first restrict to a finite
list of cycles, so the cap eventually exceeds both periods.
Apply the family label law of L15410 with the phase
projection of [[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|L15411]].
The two phase differences are independent uniforms given
the shared component. For other requested clock labels
use a single joint image in the respective finite quotients,
as allowed by [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]. On a no-visit label take the joint
image of the two coordinates modulo complete laps. On a first
visit to a site $f$ take the joint image of $\mathbb Z^2$
and add the fixed component reading of $f$ to the meeting
projection. This preserves all joint constraints.

If two paths in a shared escaping component reach a common
site, the difference of their arrival times is unique on
each clock. A second difference would repeat a site on the
common tail. Use the common site chosen from the two bounded
visits above. The two differences, in the order $+$ minus
$-$, are
$$
     W R_X(\theta,1+\theta)/\gamma+o_{\Pr}(W).
$$
Both are positive and at most $N^{0.6}$ except on vanishing
probability on this event, since $R_X$ has a tight limit
strictly above zero almost surely. Advance equally from the
common site until the lower row reaches its deadline.
The two differences are exactly the required lags. Distinct
components never meet.

All estimates just used hold outside sets of arbitrarily
small probability in the order of limits in Section 2.
Together with tightness of the component labels this gives
the joint statements, including the infinity indicators.
A fixed unscaled pair of lags therefore receives mass only
from cycles, giving $B(a,b)$. Taking the two first differences
selects exactly $p_C=p,P_C=P$. The range $[N^\rho,N^{0.6}]$
instead retains precisely the shared escaping mass in the
limit, since $\rho<1/2$. Each occupied component has positive
density by L15411.

For the pair tests in the original row order, a common site
on any shared component has a witness through $n_T$ by the
same bounded-site argument. All fixed lag equalities on cycles
can be tested at the deadlines by the phase rule. A meeting
on a nonperiodic component with a specified lag has vanishing
probability even without a deadline. As in L15411, project the
time difference onto a fixed modulus $M$ and require the
specified residue, costing at most $1/M+o(1)$, then let $M$
increase. Together with Section 1 this proves the replacements.

## 4. First simultaneous meetings

Under permanent survival a shared cycle and equality of a
phase are sufficient for the corresponding meeting. With
probability tending to one each group has already merged by
$l$ in both site and count, and no row has entered a cycle
by then on any fixed finite list of components. Indeed the
lower bound through $m$ excludes those bounded cycle sites.
For the ordinary clock the grid up to $l$ also excludes
entry at inserted sites, since entry there would be followed
by a shortcut cycle site within one step. Tightness permits
restricting to a finite list.

By Section 2 the two entrance dates differ on each clock by
a strictly positive constant times $WR_X$ up to $o_{\Pr}(W)$,
with $+$ later except on vanishing probability. A simultaneous
meeting before both entrances would force equal entrance
times. Between the entrances exactly one group is on the
cycle. At the later entrance the common phase ensures a
meeting. This proves the assertions at scale $W$. On
nonperiodic components the chance of a simultaneous meeting
vanishes by Section 3, and distinct components cannot meet.
This gives the rule with dates $1,3/2$ on dividing by $N$.

On finite counted agreement, $\upsilon_T=\tau$. Any count
differences at an earlier common shortcut site would persist
to $\tau$. Put $j=J_\tau(x)$. At ordinary date $\tau+j$ all
rows have the same site and the same numbers of halvings and
odd departures. These counts must already be equal at their
first simultaneous ordinary meeting, again by persistence of
differences. If the meeting is off any completed grid, advance
one step through a halving. This yields a completed grid
meeting with equal counts, so
$\upsilon_U\ge\tau+j-1$. In fact equality holds. Since the
starts are distinct $\tau\ge1$. Write $z$ for the common
shortcut site at $\tau$. On every row the last ordinary
step ending at date $\tau+j$ is a halving, so at date
$\tau+j-1$ all rows are at $2z$.

Under $\tau>t$ with $t/N\to c$ the mass of finite agreement
after $m$ is negligible by Section 1. Through $m$ we have
$J_a(x)=a/2+o(N)$ with conditional probability tending to one.
The lifetime and infinity indicator in [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]] therefore give
$(\zeta,3\zeta/2)$ on $\zeta\le1$. On permanent survival use
the preceding phase rule jointly with the split, paths and
labels there. The ratio of survival probabilities in Section 1
gives mass $\sqrt{s}$ to permanent survival, proving the
nonmeeting formula on either clock.

## 5. Two sign sequences on fair bits

We prove the joint limit for the centered sum. Work first
with the fair family conditioned on $\tau>m$. Fix
$0<\delta<1$ and $v=\lfloor\delta N\rfloor$.
The [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof|fair family estimates]] apply to survival
through $v$ as well as through $m$, with the same family
ranges on scale $N$. The relative mass of survival through
$m$ among survivors at $v$ tends to $\sqrt{\delta}$. In
both experiments there are two classes at $l$ and $v$ up to
negligible conditional error. Keep the same representatives,
ordering them for now by their counts at $v$. Their sum is
independent of the choice of order.

Given survival to $v$, the gap there in units of $W$ has
a positive tight limiting law. Restrict to a compact interval
of positive heights at arbitrarily small cost for fixed
$\delta$. Under survival to $m$, the chance of any tie of
the two counts on $[v,m]$ tends to zero. Indeed the meander
of duration one has strictly positive minimum on $[\delta,1]$
almost surely. The gap of the representatives in absolute
value is the count range there, read by taking the maximum
of the pair differences in the uniform path norm. Hence in
the experiment already conditioned through $v$, the second
conditioning may be replaced by **no tie through $m$**.
No tie suffices for survival and the discarded mass is $o(1)$
by the preceding probability ratio.

Given the prefix through $v$, the future low bits of the
lower site are fair. The upper site is $3^d$ times that site
plus an integral intercept with $d$ the gap. Until a tie,
whether the next two parities coincide is determined before
the next fair bit, by oddness of the slope. On unequal
parities the gap moves by a fair sign and $H$ holds. On
equal parities $H$ moves by a fair sign and the gap holds.
Generate these signs from two independent fair sequences,
using the next unused sign of the required sequence. The
conditional transition law is exact. We never condition
the two sequences on the realized numbers used.

All dates before the first tie are active in
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|the estimate for the fraction of moves]].
Apply it on scale $\sqrt N$ with $d=O(\sqrt N)$, elapsed
time at most $N$ and arbitrary integral intercept. Up to the
earlier of the first tie and $m$, the numbers of signs used
from **each** sequence differ from half the elapsed time
by $o_{\Pr}(N)$ uniformly. This estimate is before the
second conditioning.

At deterministic half speed the two sign walks divided by
$W$ converge jointly to independent standard Brownian motions
in time units $N$. Indeed, over an interval of length $u$
in those units their characteristic factors at frequency
$\xi$ are
$\cos(\xi/W)^{Nu/2+O(1)}\to e^{-u\xi^2/2}$, independently
on disjoint increments and across the two walks. For tightness
the exponential supermartingale
$\exp(\lambda S_j-j\lambda^2/2)$ for a sign walk $S$ bounds
the chance of absolute maximum above $b$ in $a$ steps by
$2e^{-b^2/(2a)}$, by stopping at the first crossing and
optimizing $\lambda$ for each sign. A union over $O(1/u)$
blocks of length $\lceil Nu\rceil$ makes oscillations above
any fixed positive fraction of $W$ negligible as $u\downarrow0$.
This also allows the random clocks up to the first tie.

For a sequence of initial scaled heights tending to $z>0$,
no tie to $m$ is asymptotically equivalent to positivity of
the deterministic half-speed gap walk with that initial
height throughout the remaining interval. Indeed if the
two decisions differ while the paths are close up to the
first tie or the end, the minimum of the deterministic
walk is close to zero. In the limit the minimum of a Brownian
motion started at $z$ over duration $1-\delta$ has no atom
at zero, by reflection. On no tie the two path approximations
hold through the end. Thus the second Brownian motion retains
its independent law after imposing no tie. This comparison
is uniform on the compact interval of heights and over
intercepts, by passing to convergent subsequences of heights.

More explicitly, in a bounded Lipschitz test of the split,
gap paths and the increments of $H$ after $v$, multiply by
the no-tie indicator before averaging over the prefix. Up to
$o(1)$ one may replace the latter increments by a fresh
Brownian motion starting from zero at $v/N$, keeping the gap
and indicator. For each fixed prefix the continuations of
all pair differences repeat the same gap with signs or zeros.
This repetition preserves the uniform bound on the Lipschitz
constant, even for growing $r$. The uniform comparison above
therefore passes to the prefix average. Dividing by the
second conditioning probability is harmless for fixed
$\delta$.

## 6. The part before the restart

It remains to control $H_a-H_l$ for $l\le a\le v$ on the
survival scale. Use the retained histories at $l$ of the fair
selection proof in L15410. They are decided at $l$ and omit
$o(C_I/\sqrt N)$ of the mass surviving to $m$. There are two
classes with gap $d=o(\sqrt N)$ and the logarithm of two plus
the absolute ordered intercept is $O(\sqrt N+\log N)$.
For their remaining fair distance $P'$,
$$
     \mathbb E[\mathbf1_{\rm retained}P']=O(C_I).
$$
Indeed $d$ is the count range, of mean at most $C_I$, and
the summed expected excess of distance over gap at selection
is $o(C_I)$.

Stop the sum of the two centered counts at their counted
agreement. Given the prefix its increments are martingale
differences bounded in absolute value by one. For the first
$u=\lceil N^{3/4}\rceil$ steps after $l$ the exponential
maximal bound of Section 5 applies, since the conditional
exponential moments are at most $e^{\lambda^2/2}$. An
excursion of size $\epsilon W$ costs less than every inverse
power of $N$. For $a\ge u$ the conditional chance of remaining
unabsorbed $a$ steps after $l$ is
$$
                         O(P'/\sqrt a).
$$
If $d>\sqrt a$ this follows from $P'\ge d$. Otherwise apply
the fair relative survival estimate of [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]] with horizon
$a$, since the logarithmic intercept bound is $o(a)$ uniformly
and $d\le\sqrt a$. Its constant, initial gap plus expected
future departures from ties, equals $P'$ by the mean absolute
gap identity. The bound follows from
$\operatorname{erf}(z)\le 2z/\sqrt{\pi}$ for $z\ge0$.

Summing gives expected further stopped duration through $v$
at most $O(P'\sqrt{\delta N})$. The probability of an excursion
of size $\epsilon W$ in this latter part is at most this
bound divided by $\epsilon^2 W^2$. Indeed stop also at the
first such excursion and sum conditional second moments of
the increments. Average over the retained prefixes, then
divide by the survival probability of order $C_I/\sqrt N$.
The conditional cost is $O(\sqrt{\delta}/\epsilon^2)+o(1)$.
On survival the stopped sums are the actual sums. Let
$\delta\downarrow0$ in Section 5, using continuity at zero
also for the independent Brownian motion. This proves the
independent process limit on the fair experiment.

## 7. Transfer of the sum

Both centered counts at the grid dates are retained in
Section 1. Between consecutive observations their deviations
from the initial centered counts are at most $B^{0.45}$
outside probability smaller than every inverse power of $B$.
Use the two-date comparison on each original row separately
and sum the binomial tail over rows and dates. The spacings
are at most $2B^{0.80}$. In the growing range the first
interval after $l$ has length $O(N^{1-\eta/4})$. The low
bits to its end are uniform up to exponentially small error
because that date is $o(B)$. A binomial maximal bound on
each row gives error $O(r\exp(-c_\epsilon N^{\eta/4}))$
at threshold $\epsilon W$. These estimates hold also on
fair bits. Thus interpolation costs $o_{\Pr}(1)$ on the
conditional scale after division by $W$.

The terminal product label error in L15410 is uniform on the
retained surviving histories, so recording the sum at grid
dates leaves the label comparison unchanged. The lags in
Section 3 are determined in the limit by those labels and
$R_X$, with errors tending to zero in probability. This proves
the asserted joint independence for the integer paths.
Since $H_m/W=b_++b_-$ and $R_X=b_+-b_-$, the endpoint
formula follows by addition and subtraction.

Finally if $l\log N=o(N)$ the probability on any original
row that $|J_l-l/2|>\epsilon W/2$ is
$O(\exp(-c_\epsilon N/l))+O(2^{l-B})$. Even after summing
over the rows this is $o(C_I/\sqrt N)$. This proves that
$B_X$ can be omitted in the stated smaller range.
