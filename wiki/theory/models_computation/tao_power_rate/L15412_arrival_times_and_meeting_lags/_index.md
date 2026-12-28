---
name: theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags
desc: |
  The last two groups' counts predict both arrival dates.
  A single extra lag test on either clock
  separates a common escaping tail from a common cycle. The
  count sum has a Brownian fluctuation independent of the
  meander governing the gap. The integer limits assume the
  finite-place rational Subspace Theorem. Escape remains open.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L15412
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, 2 and 3. Let T,U halve positive evens with odd
  steps (3y+1)/2, 3y+1 respectively. Use binary logs,
  theta=log 3, gamma=1-theta/2, B=log X, N=floor(B/gamma),
  W=sqrt(N/2), m=floor((B-B^.90)/gamma). Draw x uniformly
  on the integers in [X,2X). Take x+k_i with integer
  0=k_1<...<k_r, r>=2, h=1+log(1+k_r). Use bounded r
  and h=o(N), or h<=N^(1-eta), r<=N^(eta/100) for fixed
  0<eta<1. Let J_t count earlier odd T sites. Let tau be
  the first common date of equal T sites and counts.
  Condition on tau=infinity or, alternatively, on the event
  that the T sites at m are not all equal.
  Use least-index representatives y_+,y_- of the two groups
  at m in decreasing count order, with arbitrary distinct
  defaults. Put b_i=(J_m(y_i)-m/2)/W for i=+,-.
  The first visits to [1,K] have T date N+theta W b_i/gamma
  and count N/2+W b_i/gamma up to o_P(W), X first then K.
  On cyclic rows the same holds at cycle entry, with U date
  given by their sum up to o_P(W). On each clock the first
  simultaneous meeting on a shared cycle with matching phases
  has the plus entry date up to o_P(W).
  Use n_T=floor(N+N^.95), n_U=floor(3N/2+N^.95). Let D_V
  be the least integer a in [0,N^.6] with
  V^(n_V+a)y_+=V^n_V y_-, infinity if absent. Jointly with
  the split, meander and labels of L15410 at permanent
  survival, the lags divided by W have the following limit
  including infinity indicators. Distinct components give two
  infinities. A shared cycle gives zeros, with unscaled lags
  the independent uniform phase differences modulo its two
  periods. A shared escaping component gives
  R(theta,1+theta)/gamma, R the meander endpoint. For either
  clock and fixed 0<rho<1/2 the probability N^rho<=D_V<infinity
  tends to the sum of squared escaping component densities,
  zero iff every orbit is eventually periodic. For r=2 the
  conditional tests of L15411 keep their limits with unequal
  sites at m and meetings tested at n_V with the specified
  lags, any common site searched through n_T.
  Put H_a=J_a(y_+)+J_a(y_-)-a. Use l=ceil(sqrt(Nh)+N^.82)
  in the bounded range, replacing h under the root by h/log N
  when h=o(N/log N), or l=ceil(N^(1-eta/2)) in the second
  range. On [l,m] in units of N, interpolate (H_a-H_l)/W
  and extend constantly to [0,1]. Its joint limit is an
  independent standard Brownian motion. H_l/W is negligible
  if h=o(N/log N).
  For finite tau the first simultaneous T,U meeting times
  are tau and tau+J_tau(x)-1 respectively.
  Under tau>t, t/N tending to c in (0,infinity], append
  the first simultaneous T,U meeting times divided by N and
  their infinity indicators to L15410. For its zero time
  zeta<=1 use (zeta,3zeta/2). Otherwise use 1,3/2 on the
  respective clocks with a shared cycle and matching phase,
  infinity on each other clock.
  [map: shortcut T and ordinary U]
status: proved
tier: 0
depends_on: [L14401, L15406, L15409, L15410, L15411]
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_proof|_proof]]: Transfer visits with counts through the last observation.
Bounded sites locate the lag on each clock. Two independent
streams of signs give the count sum and the gap on survival.

[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/evidence/_index|evidence/]]: Compute first simultaneous meetings from the two actual
trajectories. Check both kinds of increments and their
stopped second moments on complete sets of binary residues.

***

**At a common late date, the extra steps needed by the group
with more odd departures distinguish a shared escaping tail
from a shared cycle. The counts before arrival predict this
delay on both clocks.**

## Statement

Assume the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]]
at infinity, $2$ and $3$. On positive integers $T,U$ halve
evens and send odd $y$ to $(3y+1)/2,3y+1$, respectively.
Use binary logs and put
$$
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad B=\log X,\quad
 N=\lfloor B/\gamma\rfloor,\quad W=\sqrt{N/2},\quad
 m=\lfloor(B-B^{0.90})/\gamma\rfloor.
$$
Take $x$ uniform on the integers in $[X,2X)$ and integer
shifts $0=k_1<\cdots<k_r$ with $r\ge2$. Put
$h=1+\log(1+k_r)$. Use either range of [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]].

* $r$ bounded, $h=o(N)$.
* $h\le N^{1-\eta}$ and $r\le N^{\eta/100}$ with fixed
  $0<\eta<1$.

Let $J_t(y)$ count odd departures before shortcut date $t$.
At date $t$ group the rows $x+k_i$ by the pair
$(T^t(x+k_i),J_t(x+k_i))$. Let $\tau$ be the first date of
one group. For each $V=T,U$ write $\upsilon_V$ for the first
date of equal $V$ sites across **all** rows, regardless of
counts. Missing dates are infinity. Use the components, densities
$d_C$, periods $p_C,P_C$, phases and limits $S_T,S_U$ of
[[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|L15411]].

### 1. Permanent disagreement and arrivals

For Sections 1 through 3 condition on either of the events
$$
   \{\tau=\infty\},\qquad
   \mathcal D_X=\{T^m(x+k_i)\text{ are not all equal}\}.
$$
Their symmetric difference has relative probability $o(1)$.
With probability tending to one there are two groups at $m$
with distinct counts. Choose the least index in each and call
their **starting values** $y_+,y_-$, higher count first.
Use arbitrary distinct rows on the exceptional event. For
$i\in\{+,-\}$ let $C_i$ be the component of $y_i$, and put
$$
 \begin{aligned}
 b_i&=(J_m(y_i)-m/2)/W,\qquad R_X=b_+-b_-,\\
 t_i^*&=N+\theta W b_i/\gamma,\qquad
 j_i^*=N/2+W b_i/\gamma,\qquad n_i^*=t_i^*+j_i^* .
 \end{aligned}
$$
Use the joint limit of [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]] on permanent survival. The
ordered groups have the oriented split law there. The gap
path has a standard Brownian meander of duration one, with
$R_X$ tending to its endpoint $R$ of density $z e^{-z^2/2}$
on $z>0$. Components are drawn independently with masses $d_C$,
independently of the split and meander. Keep the finite readings
from the same draws throughout.

Let $t_i$ be the first shortcut visit date to $[1,K]$, infinity
if absent. For every
$\epsilon>0$,
$$
 \lim_{K\to\infty}\lim_{X\to\infty}
   \Pr\left(
     \begin{array}{c}
       m\le t_i<\infty,\quad
       |t_i-t_i^*|+|J_{t_i}(y_i)-j_i^*|\le\epsilon W\\
       \text{for both }i=+,-
     \end{array}
   \right)=1 .
$$
All probabilities in these sections use the specified conditioning.
On cyclic rows the first shortcut cycle entrance has date and
count $t_i^*,j_i^*$ up to $o_{\Pr}(W)$, and the first ordinary
cycle entrance has date $n_i^*+o_{\Pr}(W)$. On a shared cyclic
component the first simultaneous meeting, when finite, has
date $t_+^*+o_{\Pr}(W)$ for $T$ and $n_+^*+o_{\Pr}(W)$ for $U$.
These assertions on events bound the probability of the event
**and** an error above $\epsilon W$, without dividing by the
event's probability.

### 2. A finite comparison on either clock

Use the integer dates
$$
 n_T=\lfloor N+N^{0.95}\rfloor,\qquad
 n_U=\lfloor3N/2+N^{0.95}\rfloor .
$$
Let $D_V$ be the least integer $0\le a\le N^{0.6}$ with
$$
                  V^{n_V+a}y_+=V^{n_V}y_- ,
$$
or infinity if absent. The joint limiting rule for
$(D_T,D_U)/W$ includes both infinity indicators.

* Distinct components give $(\infty,\infty)$.
* A shared cyclic component $C$ gives $(0,0)$. The **unscaled**
  lags there are asymptotically the two travel-time phases of
  $+$ minus those of $-$, taken in the least nonnegative
  residues. Given $C$ these are independent uniforms modulo
  $p_C,P_C$, before imposing further phase conditions.
* A shared escaping component gives
  $R(\theta,1+\theta)/\gamma$.

Consequently, for either clock and fixed $0<\rho<1/2$,
$$
 \Pr(N^\rho\le D_V<\infty)\longrightarrow
          \sum_{C\ \mathrm{escaping}}d_C^2 .
$$
This limit is zero if and only if every positive orbit is
eventually periodic. For fixed integers $a,b\ge0$,
$$
 B(a,b)=\lim\Pr(D_T=a,D_U=b)
      =\sum_{\substack{C\ \mathrm{cyclic}\\ p_C>a,\ P_C>b}}
                   \frac{d_C^2}{p_CP_C}.
$$
At periods $p,P$ the sum of $d_C^2$ is therefore
$$
 pP\big(B(p-1,P-1)-B(p,P-1)-B(p-1,P)+B(p,P)\big).
$$

For a pair $x,x+k$ with $\log k=o(B)$ use $\mathcal D_X$
and keep the **original** row order. All the conditional
probabilities in [[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|L15411]] retain their limits when each
$E_V(a)$ is tested by $V^{n_V}x=V^{n_V+a}(x+k)$ and any
common site is sought through $n_T$ on both shortcut paths.
For example, at $k=1$ the fraction with $U^{n_U}x=U^{n_U}(x+1)$
among pairs with distinct shortcut sites at $m$ tends to
$S_U$. A limit of $1/3$ is equivalent to every positive
start reaching one.

### 3. The joint count fluctuation

In the bounded range set $l=\lceil\sqrt{Nh}+N^{0.82}\rceil$,
replacing $h$ under the radical by $h/\log N$ if
$h=o(N/\log N)$. In the second range take
$l=\lceil N^{1-\eta/2}\rceil$. Put
$$
 H_a=J_a(y_+)+J_a(y_-)-a,\qquad B_X=H_l/W .
$$
For $l\le a\le m$ interpolate $(H_a-H_l)/W$ linearly at times
$a/N$ and extend constantly to both ends of $[0,1]$. Jointly
with the split, gap paths, labels and lags this process tends
to an independent standard Brownian motion $G$. In particular
$$
  (b_+-B_X/2,b_--B_X/2)
   \ \Longrightarrow\
       \big((G(1)+R)/2,(G(1)-R)/2\big).
$$
For $h=o(N/\log N)$, including the second range, $B_X$ can
be replaced by zero here. No marginal limit for $B_X$ is
asserted for larger $h$.

### 4. Conditioning at an earlier date

Whenever $\tau<\infty$ there is an exact identity
$$
      \upsilon_T=\tau,\qquad \upsilon_U=\tau+J_\tau(x)-1 .
$$
Now condition on $\tau>t$ with $t/N\to c\in(0,\infty]$
and set $s=\min(c,1)$. Append the first simultaneous meeting
times $(\upsilon_T,\upsilon_U)/N$ and their infinity indicators
to the law in [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]. The meander now has duration $s$.
Continue it with independent Brownian increments until its
first zero $\zeta$ after $s$.

* On $\zeta\le1$ use $(\zeta,3\zeta/2)$.
* On $\zeta>1$ use the two independent labels of the split.
  For a shared cycle use $1$ if the shortcut phases agree
  and $3/2$ if the ordinary phases agree, in their respective
  coordinates. Set each remaining coordinate to infinity.
  In the absence of a shared cycle both are infinite.

In particular
$\Pr(\upsilon_V=\infty\mid\tau>t)\to\sqrt{s}(1-S_V)$.
All joint comparisons here use the bounded Lipschitz convention
of [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]] with uniform path norm, discrete labels, splits and
indicators, and distance $|\arctan u-\arctan v|$ on extended
times and lags. If additional first-visit or clock labels
are requested, project the same joint reading to all of them.
Conditioning further on a specified component requires positive
limiting mass.

## What it says

Both finite lag measurements use the same fluctuation $R$.
On a shared escaping tail the group with more odd steps is
behind on both clocks. The two lag estimates differ by
$WR/\gamma$ in the limiting description. On a common cycle
the bounded residue ranges take the place of the growing lag.

## What it does not give

The escape test allows additional cycles. It does not show that
its limit vanishes. The finite replacements use the octave and
the stated small shifts. The conditional meeting probabilities
in L15411 have a wider range. No error rate is supplied at
either deadline.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits/_index|L14417]] gives deadlines for visits to one and a bound on
witnesses of eventual intersections. [[theory/models_computation/tao_power_rate/L14392_joint_collisions_on_two_clocks/_index|L14392]] relates the
two cycle entrance times on one start. [[theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_index|L14548]] recovers the
squared escaping masses from signed shortcut lags, including
a parity weight on neighbors. [[theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags/_index|L14553]] treats moving multiples.
[[theory/models_computation/tao_power_rate/L14550_first_odd_mergers_of_neighbors/_index|L14550]] gives the joint endpoint law at a first odd merger on
a restricted set of neighboring pairs and resolves the two
parents there. [[theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers/_index|L14524]] and [[theory/models_computation/tao_power_rate/L14547_equal_counts_in_one_octave/_index|L14547]] use reciprocal weights.

The escape mass and its interpretation are already present
in those tests. Here the lag comparison needs only the
ordering by counts at $m$. It gives both clocks on the same
sample, also for growing translated families, with the
arrival predictions, full shared fluctuation and the earlier
conditioning rule for first simultaneous meetings.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library pages were searched for meeting lags,
permanent disagreement, two clocks, cycle entrance, common
sites, Rayleigh limits and Brownian meanders. Related passages
in the paper were checked. This is a comparison within that
corpus, without a claim of outside priority.

## Standing

Recorded at tier 0. An Astra writer gave the arrival, lag and
meeting arguments in a working text. Separate Astra readers
independent of the writer and the card's author challenged
the arguments with the preceding estimates assumed. The
card's author, Astra in a further context, read the arguments
and assessments, derived the steps here, obtained the exact
first ordinary meeting date
on finite agreement and used a restart at a fixed fraction of
$N$ for the independent Brownian limit. The source readings
concerned the one-step meeting bound and an earlier restart
by gap height. No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]] supplies the family and path laws,
selection, transfer of observations and conditional label estimates.
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]] supplies the visit estimate after restart and the clock
quotients. The residue estimate for these integer limits
uses the finite union of proper subspaces in
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, $2$ and $3$, with fixed
dimension, coordinate forms except for one sum at $2$, and
$\epsilon=1/12$. The library checked the statement. The proof
of the published theorem was not verified.
[[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|L15411]] gives the phase rule, the meeting limits
and positivity of each component density. For the count sum,
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]] supplies the fraction of moves up to the first tie,
and the fair survival bound in [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]] controls the initial
fluctuation. These inputs were read for the clauses used
and taken as stated.

## How to verify

In the [proof](_proof.md) check which counts the observation
grid retains, the order of the visit limits, the direction of
the lag, and independence after conditioning on survival.
The [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/evidence/_index|finite checks]]
compare both meeting dates with counted agreement and test the
two kinds of sign increments on complete sets of binary residues.

## Roadmap

Prove that the growing-lag probability tends to zero. This
would rule out all escaping components.
Can one remove the centering at $l$ for the full bounded-family
range?
