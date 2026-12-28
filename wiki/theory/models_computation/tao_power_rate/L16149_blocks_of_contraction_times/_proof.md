---
name: theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_proof
desc: |
  Align all births on common low bits. Bound the second
  moment of the number of states after a fixed fraction
  of the available bits. Use finite grids for the list
  and remove one ternary progression for the tails.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_index|the block estimates and limit]].
All logarithms below are binary except $\ln$.
Use $J_t$ for the number of odd departures before date
$t$ from a single start.

## 1. The common observation

Let $V=2^m Y+R$, $0\le R<2^m$. Up to exponentially
small error we can use uniform $R$ independent of a
uniform integer $Y$ on the octave of log height
$B'=B_0-m$. This follows by counting the two possible
incomplete cells. The same comparison applies through
$m+l$ low bits when $l\le B/2$. In bounds involving
only polynomially many paths every such error is
negligible. Use exact fair bits for estimates of
unbounded auxiliary offsets and transfer probabilities
or polynomially bounded variables afterwards.

Conditional on the low $r$ bits of $V$, a site in (1)
has slope $3^{c_r+i}$ on the unread integer. A step
using parity $e$ multiplies this slope by $3^e$ on
the next unread integer. In particular the next bit
gives either parity with equal probability on each
fixed path. Agreement in site and count is determined
by the bits already read since equal counts give
identical slopes. By date $m$ the state is
$$
       (3^aY+\lfloor3^a\zeta\rfloor+w,\ a),
       \qquad \zeta=R/2^m,\qquad a=c_r+i+J_{m-r}(x),           \tag{4}
$$
with integer $a,w$ determined by $R$. For some fixed
$A_1$ we have simultaneously with probability tending
to one
$$
       |a-m/2-\beta r|\le B^{1/3},\qquad |w|\le B^{A_1}.        \tag{5}
$$
The first bound follows from the binomial tail on
$m-r$ fresh bits, $c_r=r/\theta+O(1)$ and the union
bound over the polynomial list. For the second, measure
the signed offset from $3^{a_t}2^{-t}V$ at each date $t$
using the current count $a_t$. It starts of magnitude
at most $B^A+1$ and a parity $e$ sends it from $u$ to
$(3^eu+e)/2$. The conditional expectation of its
absolute square root is at most
$(1+\sqrt3)\sqrt{|u|}/(2\sqrt2)+1$. The coefficient
is less than one. Markov's inequality and the union
bound prove (5) since the floor changes an offset by
less than one. Even without (5) the logarithm of two
plus any absolute offset is $O(m+\log B)$ at date $m$.

We will wait another $l=\lfloor\epsilon B\rfloor$
steps, with $\epsilon>0$ fixed sufficiently small.
With exponentially high probability none of (1) has
visited $D\cup F$ by then. In
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
`label_facts` (a)–(c),(e) give $h(x)\le16\log x$,
$h$ equal to the first entrance time into $D$, and
$\#(D\cap[1,N])\ll N^{1-\eta}$ with $0<\eta<1$.
Each birth has point probabilities $O(2^{-B})$ since
$3^{c_r+i}2^{-r}\gg1$, and size at most $2^{B+O(\log B)}$.
Through $t$ steps it has size at most $2^{B+O(\log B)+t}$
and any endpoint has at most $2^t$ preimages. The sum
of these bounds for $t\le m+l$ and all births is
exponentially small for $2\epsilon<\eta$. The same
argument works for a polynomial list of comparison
paths at date $m$, conditional on $R$, if their initial
size is at most $2^{B+O(\sqrt B)}$ and point masses
are $O(2^{-B'})$. On avoidance to this date, future
records are read from the observed states with their
absolute dates and adjusted counts.

## 2. Moments at the observation

We give a uniform bound that also controls the
number of different records on exceptional events.
Starting at date $m$ with the fair bits of $Y$, let
$N_t$ be the number of distinct site and count pairs
after $t$ more steps. Let $P_t$ be the range of their
counts and $\Sigma_t$ the sum of square roots of
absolute offsets, one per pair. The offsets continue
to be measured against $3^{a_{m+t}}2^{-m-t}V$.
Conditional on any prefix write $N,P,\Sigma$ for
the current values. The restart bounds of
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552, proof (6)–(7)]]
give, with $d=C_0\lceil\log(2+N+\Sigma)\rceil$ for a
fixed large integer $C_0$ and $U=1+P+d$,
$$
 \mathbb E(N_d+\Sigma_d)\ll U,\quad
 \mathbb E N_{d+j}\le1+O(U/\sqrt j),\quad
 \mathbb E\Sigma_{d+j}\ll U\quad(j\ge1),                       \tag{6}
$$
where subscripts here count from the restart.
The bounds apply to signed offsets. The difference
of the upper site and $3^g$ times the lower at gap $g$
of counts is the same difference of offsets, an
integer. The lower site's odd slope gives fair bits,
and the square root estimate uses absolute values.
These are precisely the hypotheses in that proof.

At date $m$, $P$ and the initial delay $d$ are
$O(\sqrt B)$ deterministically, even conditional on $R$.
Consequently for $C_1\sqrt B\le t\le l$ with $C_1$
large enough,
$$
              \mathbb E N_t\ll1+\sqrt{B/t},\qquad
              \mathbb E\Sigma_t\ll\sqrt B .
$$
We also have, through $l$ steps, a bound $O(\sqrt B)$
in second norm on the maximum over paths of the
absolute centered count increment from date $m$.
For the initial $\lceil C_1\sqrt B\rceil$ steps use
the deterministic length. Divide the rest into
intervals from $t$ to $\min(2t,l)$, doubling $t$.
On each, every path follows some current representative.
The conditional binomial maximal bound for each one
and then the union bound give a tail
$\min(1,C\mathbb E N_t e^{-c z^2})$ at $z\sqrt t$.
Thus the maximum on that interval has second norm
$O(\sqrt{t\ln(2+\sqrt{B/t})})$. Sum these norms,
using $\sum_{j\ge0}2^{-j/2}\sqrt{1+j}<\infty$.
In particular $\|P_t\|_2\ll\sqrt B$ throughout. Hence
at the waiting date, for the final counts $a'$,
$$
 \mathbb E\max_{\rm paths}
          |a'-(m+l)/2-\beta r|^2\ll B,                         \tag{7}
$$
using the deterministic $O(\sqrt B)$ initial errors.

For $B^{3/4}\le t<t+j\le l$ with $t/2\le j\le2t$,
restart (6) at $t$. Here $\|\log(2+N_t+\Sigma_t)\|_2
\ll\log B$ by integration of the first moment bound.
The event that the new delay exceeds $j/2$ has probability
$O(\sqrt B e^{-c j})$ by the same bound. Even multiplying
by the polynomial list length is harmless. On the
complement use (6) and the range bound to obtain
$$
       \|\mathbb E(N_{t+j}\mid\text{prefix at }t)\|_2
                     \ll 1+\sqrt{B/t}.
$$
As $N_{t+j}\le N_t$, Cauchy-Schwarz yields
$\mathbb E N_{t+j}^2\ll (1+\sqrt{B/t})(\mathbb E N_t^2)^{1/2}$.
Iterate backwards at $\lfloor l2^{-i}\rfloor$ for
$0\le i\le\lceil2\log\log B\rceil$. These times exceed
$B^{3/4}$ for large $B$. In the logarithm the costs
sum to $O_\epsilon(\sum_{i\ge0}(1+i)2^{-i})$, and
the last log moment is $O(\log B)$ multiplied by at
most $(\log B)^{-2}$. Thus $\mathbb E N_l^2=O(1)$.
Both counts in (b) are bounded by $N_l$ except on
the exponentially small event in Section 1, where
the original polynomial length suffices. This proves
the second moment assertions.

## 3. The two tails

First take an unrestricted integer octave of real log
height $H$. For $u,R\ge1$ the following bounds hold
for an individual start.
$$
 \Pr(|h-H/\gamma|>u\sqrt H)\ll e^{-c u^2}+H^{-4},
 \qquad \Pr(\Lambda\ge R)\ll R^{-\eta}.                       \tag{8}
$$
The second follows by restricting `landing_label_tail`
of the paper file in Section 1 to this octave. For
the first it suffices to sample up to $2^{H+1}$, then
restrict at bounded cost. Take $v=H+1$, $q=H^{1/3}$.
Use [[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_index|L14129]]
and `fair_walk_coupling_count` of
`paper/parts/p01_one_random_start/fair_walk_coupling.tex`.
For a fair count process $S_i$ set $v_i=v-i+\theta S_i$
and stop at the first $\tau$ with $v_\tau\le q$.
Outside probability $O(H^{-4})$, simultaneously up to
$\tau$ the actual count differs from $S_i$ by
$O((1+v_i)^{1/4})$, and after an additional $O(q^{1/8})$
steps the true site agrees with that many steps from
a start at most $2^q$. Except with the same error
the original log size is at least $v-q/8$ and the
minimum site has log size below $q/2$ by (8)'s second
bound for the full sample. Thus through $\tau$ the
true log sizes are at least
$v_i-q/8-O((1+v_i)^{1/4})\ge3q/4$, since the affine
correction is nonnegative and $v_i>q-1$. At the delayed
date the site is at most $2^{2q}$. The deterministic
bound on $h$ now gives $\tau<h\le\tau+O(q)$.
For $\tau>v/\gamma+u\sqrt H$ use the deviation of
$S_i-i/2$ at the indicated date, rounded down. For
$\tau<v/\gamma-u\sqrt H$ use its maximum absolute
deviation through $v/\gamma$. Both cost $O(e^{-c u^2})$
by the bounded step inequalities for $1\le u\le C\sqrt H$,
as $q=o(\sqrt H)$. For the assertion about $h$ larger
$u$ are unnecessary by $h\le16\log x$. Absorb a
constant rescaling of $u$. This proves (8).

The same estimates with extra error $O(H^{-4})$ hold
for one residue class modulo $3^a$ if $0\le a\le c_1 H$
for a sufficiently small absolute $c_1>0$. Indeed
use another $t=\lfloor c_2 H\rfloor$ steps with $c_2$
fixed small. Both samples avoid $D$ to this date
except with exponentially small probability by the
same preimage bound as in Section 1, now with point
probabilities $O(2^{-H+\theta a})$. First choose
$2c_2<\eta/2$, then $\theta c_1<\eta/4$. With $c_1$
still smaller apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
on the unrestricted octave of length $2^H+O(1)$,
step one, exponent of saving four and time fraction
$c_2/2$. The modulus is then below its allowed fixed
power of the length. The joint laws of site and count
at $t$ differ by $O(H^{-4})$ in summed absolute mass.
Off the early event, $h$ and $\Lambda$ are determined
by that site and the elapsed time. This proves the
extension.

Now take $\epsilon$ in the observation delay small
enough for this extension. Conditional on the low
$m+l$ bits of $V$, choose one representative of each
distinct observed pair by a fixed ordering. Its count
$a'$ satisfies $0\le a'\le l+O(\sqrt B)$.
Its site has slope $3^{a'}$ on the unread integer
and lies on one class modulo $3^{a'}$ in a translated
octave of log height
$$
                    H=B_0-m-l+\theta a'.
$$
The translation is $2^{O(m+l+\log B)}$ in magnitude by
the affine recursion, and $H\asymp B$. For sufficiently
small fixed $\epsilon$ the translation and rounding
of the two ends cost exponentially little in total
variation, since the progression has $2^{B_0-m-l}+O(1)$
points. Also $a'\le c_1H$. Apply the extended (8) to
each representative conditional on the prefix, without
conditioning on early avoidance. Summing costs a
bounded factor since $\mathbb E N_l=O(1)$. Add the
early error from Section 1. For the time estimate use
$$
 m+l+H/\gamma-r-B/\gamma
       = (\theta/\gamma)(a'-(m+l)/2-\beta r)+O(1).
$$
The maximum of the right side costs $O(u^{-2})$ in
probability at scale $u\sqrt B$ by (7). This proves (3)
after splitting the tolerance between the two errors.

## 4. Finite grids with a common observation time

We now assume the Subspace Theorem as in (a). We work
conditionally on $R$ satisfying (5). For any closed
subinterval $[s_0,s_1]$ of $[0,K]$ of positive length,
the relevant exponents $a$ at date $m$ lie in the
integer strip with endpoints
$$
      m/2+\beta s_i\sqrt B+(-1)^{i+1}2B^{1/3},\qquad i=0,1,
$$
rounded outwards. Write the resulting strip $[a_0,a_0+d]$.
For large $B$ its lower endpoint is positive. Enlarge
(4) to all exponents in this strip and all shifts
$|w|\le B^{A_1}$. The starting count for these comparisons
at date $m$ is the exponent.

Use `short_intervals_grid` of
`paper/parts/p02_two_starts/short_intervals.tex` on the
next $l$ low bits. Its input has exponents $0$ to $d$
with $d/\sqrt l$ tending to a finite limit, common
phase in $[0,1)$ and all integral offsets of logarithmic
size $o(\sqrt l)$. Here subtract $a_0$ from the counts
and use as variable
$3^{a_0}Y+\lfloor3^{a_0}\zeta\rfloor$ with phase the
fractional part of $3^{a_0}\zeta$. This gives exactly
the enlarged family. Its low bits are fair up to
exponentially small error by oddness of the multiplier.
Thus except with probability tending to zero in the
successive limits $B\to\infty$, $k\to\infty$, every
adjusted state at observation occurs on the grid
$$
              a=a_0+\lfloor td/k\rfloor,\quad w=0,
                         \qquad 0\le t\le k.                   \tag{9}
$$
The estimate is uniform in the phase.

Conversely fix $k$. For each grid point take a date
$r$ within a bounded distance of
$(s_0+t(s_1-s_0)/k)\sqrt B$ inside the subinterval.
Even for open ends this is possible. All its paths
and the grid point in (9) have exponents in a strip
of length $O(B^{1/3})$. Recenter this strip as above
and apply (6) with all offsets up to $B^{A_1}$,
measuring them relative to the variable plus its phase.
The initial count range is $O(B^{1/3})$, the logarithm
in the delay $O(\log B)$, and the expected number
of states at observation is at most
$1+O((B^{1/3}+\log B)/\sqrt l)=1+o(1)$. Thus **all**
paths from that date agree with the grid point by
observation, with probability tending to one. The same
argument works at each separately specified deterministic
date, comparing to the nearest exponent to $m/2+\beta r$
with zero shift. Use (9) also for the entire interval.
A finite union proves the two inclusions and incidence
comparisons simultaneously, including any nonempty
choices at all dates. The argument for an open subinterval
uses the same enclosing strip as for its closure.

For fixed $k$ use
[[theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/_index|L16146]]
on the union of the finite grids and the comparison
points for the named dates. The variable $Y$ has
log height $B'$, the counts are the deterministic
exponents given $R$ and the intercepts have logarithms
$O(\sqrt B)=o(B')$. The result applies uniformly by
taking sequences of the allowed phases. The early
visits excluded in Section 1 are negligible for these
grids as well. Hence all records and exact agreements
transfer through the common observation time. This
also transfers the permanent partition, since equality
once achieved persists, including from any earlier date.

At a scaled starting date $s$ the Brownian position
for the fixed-list law starts at
$$
          a/M_{B'}=\sqrt{\gamma/B}\,m+\kappa s+o(1).
$$
The two clock shifts in passing from the law at $B'$
to (2) are
$$
 \frac{m+(B'-B)/\gamma}{\sigma_B}
    =-\sqrt{\gamma/B}\,m+o(1),\qquad
 \frac{B'-B}{2M_B}=-\sqrt{\gamma/B}\,m+o(1).
$$
The respective scale ratios tend to one. Thus both
clocks use the same translated endpoint, with initial
position $\kappa s$ after translation.

## 5. Filling each subinterval

Construct a consistent countable coalescing system
using the finite laws, which restrict consistently
by the Brownian strong Markov property. A mesh in an
interval of length $D_0$ containing its two endpoints
and with successive gaps $g_i$ gives expected image
count
$$
              1+\sum_i\operatorname{erf}(g_i/2).
$$
Indeed order is preserved and adjacent disagreement
has this probability by reflection of a Brownian
difference of variance two at time one. Here
$\operatorname{erf}(z)=2\int_0^z e^{-u^2}du/\sqrt\pi$.
Along refining meshes through the countable set,
monotone convergence gives $1+D_0/\sqrt\pi$, since the
derivative at zero of $\operatorname{erf}(g/2)$ in $g$
is $1/\sqrt\pi$. In particular the count is finite
almost surely. Including a finite number of additional
positions or a second dense set gives the same image
almost surely by taking the union and comparing
expectations. Either endpoint alone agrees with an
arbitrarily near interior path with probability tending
to one by the same reflection formula. End conventions
therefore do not matter.

For each of the finitely many subintervals the expected
number of positions missed by its limiting grid is the
difference of these means, tending to zero as $k$ grows.
Use shared independent labels on the resulting image.
The finite comparisons in Section 4, first with $k$
fixed and then increasing, prove the joint list limit
and exact agreement assertions. In particular independent
marks are assigned once per distinct endpoint. The
second moments of Section 2 give uniform integrability,
so both stated means follow.
