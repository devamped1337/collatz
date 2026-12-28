---
name: theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/pair
desc: |
  Restart two fair paths to get the normal and Rayleigh limits.
  A delayed comparison transfers the limits to integer starts.
  Common changes of scale make each cycle phase uniform
  separately, which is enough for the length increments.
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/pair

***

We give the probability estimates for
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|the length differences]].
Use the notation of the statement throughout. We use the results
in `paper/parts/p02_two_starts/` identified below. The
separated-scales comparison uses the stated arithmetic hypothesis.

## 1. The fair endpoint

Use common fair low bits for the two starts $x,x+1$. Equivalently
use $x$ uniform on $2^n$ consecutive positive integers when testing
through time $n$. Let $S_i$ mean that site and odd count do not
both agree at time $i$. Agreement is permanent. Put
$$
 g_i=|J_i(x+1)-J_i(x)|,\qquad
 h_i=J_i(x+1)+J_i(x)-i .
$$
By the fair part of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]],
$$
 L=\lim_i\mathbb E g_i\in[1,\infty),\qquad
 p_i=\Pr(S_i)\sim 2L/\sqrt{\pi i}.
$$
Indeed the increment of the expected absolute gap counts
departures from ties. This identifies the $L$ there at offset
zero and shift one.

On $S_i$ each centered count divided by $\sqrt i$ has bounded
moments of every fixed positive order, uniformly for $i\ge1$.
To see this, partition at $s_k=\lfloor i/2^k\rfloor$ down to
zero. Conditional on the low $s_{k+1}$ bits the ensuing parities
of either row separately are fair bits. The current site has
odd slope in the unread integer, so this follows one bit at a
time. On the interval $(s_{k+1},s_k]$ of count indices test the
absolute centered increment against
$z\sqrt i(1-2^{-1/4})2^{-k/4}$ for $z\ge1$. The thresholds sum
to at most $z\sqrt i$. For survival to $i$ we also need $S_{s_{k+1}}$,
known at the left endpoint. Multiply the binomial tail bound
by $p_{s_{k+1}}$ and divide by $p_i$. Summation bounds the
conditional probability of exceeding $z\sqrt i$ by
$$
 C\sum_{k\ge0} 2^{k/2}\exp(-c_1 z^2 2^{k/2})
      \ll\exp(-c_2 z^2)
$$
for absolute positive constants.

We claim that on $S_n$ the conditional law satisfies
$$
 \frac{(h_n,g_n)}{\sqrt{n/2}}\ \Longrightarrow\ (G,R).       \tag{1}
$$
We give a two-row argument since the first-pair theorem in
`several_tracks.tex` assumes at least three rows.

Fix $0<\delta<1/2$ and restart at $t=\lfloor\delta n\rfloor$.
Conditional on the common prefix, the row with smaller count
has a uniform site $Y$ modulo $2^{n-t}$. The other has site
$3^{g_t}Y+I$ with integer intercept $I$. Break ties either way.
The description follows by applying the two affine parity words
to the same next bits. Outside a set of probability $O(n^{-9})$
we have $g_t+\log(2+|I|)=O(n^{0.54})$. Indeed the proof of
`pair_law_cutoff` in `pair_law.tex` bounds the cost of discarding fair histories
through $t$ on which either count deviates from half the time by
more than $n^{0.54}$ or $|I|>(1+3^{g_t})n^{20}$, taking its
integer parameter $b=n$ and initial offset and shift $0,1$.

For the final counts replace $3^{g_t}Y+I$ by $3^{g_t}Y$.
The low bits of $3^{g_t}Y$ are uniform. Thus
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with zero offset, shift $I$, and $n-t$ steps gives conditional
error $O(n^{-0.23})$ by counted coalescence, zero if $I=0$.
The test depends on counts fixed by low bits, so they can be
represented by sufficiently large positive integers. The error
on histories in $S_t$ is multiplied by $p_t$.

Take a continuous compactly supported test $f(u,v)$ on
$\mathbb R\times(0,\infty)$ and extend it by zero at $v=0$.
A test of this form on the final scaled center and gap vanishes
off $S_n$. On $S_t$ write $(z,r)=(h_t,g_t)/\sqrt{n/2}$.
For the new rows the conditional expectation tends, uniformly
on compact sets of $(z,r)$, to
$$
 K_s(z,r)=\int_{\mathbb R}\int_0^\infty
 f(u,v)\phi_s(u-z)\big(\phi_s(v-r)-\phi_s(v+r)\big)\,dv\,du,
 \qquad s=1-\delta,
$$
where $\phi_s$ denotes the centered normal density of variance
$s$. For this use `tracks_coalescing_rows` in
`several_tracks.tex` with one uniform word of length $n-t$,
two identical rows $(1)$, exponents $0,g_t$, and the large
parameter there asymptotic to $\gamma(n-t)$. Absorb its common
power of three into the uniform word. On any sequence with
convergent $(z,r)$ the scaled starting positions in that
proposition converge. Adding the common centered count at $t$
and rescaling time and space gives independent standard Brownian
motions up to contact for the coordinates $(2J_i-i)/\sqrt n$.
Their sum and ordered difference divided by $\sqrt2$ are
independent standard Brownian motions up to the gap hitting
zero. The contribution from contact is zero. Reflection in
the gap coordinate gives the displayed kernel. Sequential
convergence and continuity give the compact uniformity.

The conditional moment bounds at $t$ give tightness of $(z,r)$
on $S_t$. Since $p_t=O_\delta(n^{-1/2})$, the expectation of
the original test is therefore
$\mathbb E[\mathbf1_{S_t}K_s(z,r)]+o_\delta(n^{-1/2})$.
With $\phi=\phi_1$, Taylor expansion gives
$$
 K_s(z,r)=2r\int_{\mathbb R}\int_0^\infty
       f(u,v)v\phi(u)\phi(v)\,dv\,du
       +O_f(z^2+r^2+\delta).
$$
The error bound is global by bounded derivatives of the
Gaussian kernels for $1/2\le s\le1$. Integrated on $S_t$ the
error is $O_f(\delta p_t)$ by the second moment bound.
Furthermore $\mathbb E[\mathbf1_{S_t}r]\sim L\sqrt{2/n}$.
Divide by $p_n$, take $n$ to infinity, and then let $\delta$
decrease to zero. The limiting density is
$\phi(u)v e^{-v^2/2}$ on $v>0$. It has total mass one, proving
(1) also for bounded continuous tests. This excludes any
residual mass at the diagonal.

## 2. Integer starts and early counts

Write $A_X=S_m$ in the integer sample. First record a bound
that applies to each row $y=x,x+1$ separately. Except on a
set of probability $O_D(B^{-D})$ for every $D>0$, the row
satisfies
$$
 \begin{aligned}
 |2J_m(y)-m|&\le \sqrt B\ln B,\\
 c(k-N/2)&=2J_m(y)-m+O(B^{0.475}),\\
 0\le F_l(y)&\ll B2^{-B^{1/4}/2}\qquad(0\le l\le k)
 \end{aligned}                                                    \tag{2}
$$
for some odd count $k$, with all sites through the date
producing $k$ above $2^{B^{1/4}/2}$ and that date after $m$.
Here $F_l(y)=\log(\mathcal R^l(y)/(3^l y))$.

Indeed use `fair_walk_coupling` part (b) of
`paper/parts/p01_one_random_start/fair_walk_coupling.tex`
at $v=\log(2X+2)$ and height threshold $B^{1/4}$.
Restricting the integer to either row's octave costs a bounded
factor in failure probabilities. Let $A_i$ count the first $i$
fair ones and $v_i=v-i+\theta A_i$. Up to the first crossing
$t$ to height at most $B^{1/4}$, the count discrepancy is
$O((1+v_i)^{1/4})$ outside the indicated errors. Binomial tails
through $2N$ give
$\max_{i\le2N}|2A_i-i|\le\sqrt B(\ln B)/2$. Thus
$|t-N|\le B^{2/3}$ and $m<t$. On the deterministic interval
from $m$ to $\lceil N+B^{2/3}\rceil$ of length $O(B^{0.90})$,
the centered fair counts vary by at most $B^{0.475}$, again by
binomial tails. We have
$$
 c A_t=v+2A_t-t-v_t,\qquad B^{1/4}-1<v_t\le B^{1/4}.
$$
Take $k=J_t(y)$ to get the count bounds. The nonnegative
correction at date $i\le t$ gives
$\log T^i y\ge v_i-O((1+v_i)^{1/4})\ge B^{1/4}/2$
for large $B$. The product formula in the [proof](_proof.md)
gives the last estimate of (2). These bounds on the row
alone need no joint coupling of both starts.

For this comparison use local variables $b=\lfloor B\rfloor$,
$d=\lfloor b^{0.84}\rfloor$ and $n=m-d$. Use `pair_law_cutoff` with $w=B$, initial count
offset zero, and shift one. Indeed $|w-b|<1$ and
$0<n\le\lfloor(b-b^{0.90})/\gamma\rfloor$ for large $B$.
Tests in $[0,1]$ of the sites and counts at $m$ and their
futures have additive comparison error $O(b^{-0.68})$.
The experiment on the other side takes a fair history to $n$.
It discards histories of total probability $O(b^{-9})$ and
keeps both counts there, denoted below by $p_i$. On retained histories the row
of smaller count has fresh uniform integer site $Y$ in
$[2^v,2^{v+1})$ and the other has site $3^gY+I$, with
$$
 \begin{aligned}
 v&=B-n+\theta\min_i p_i
       =B^{0.90}+\gamma d+O(B^{0.54}),\\
 g&=g_n\le2b^{0.54},\qquad |I|\le(1+3^g)b^{20}.
 \end{aligned}
$$
The two restarted paths run for $d$ steps to the observation.

Survival at $m$ requires fair survival to $n$ in this experiment.
On $S_n$ we can require $g\ge b^{0.48}$ at relative cost $o(1)$
by (1). Given a retained history the next $d$ bits of either
site separately are uniform up to $O(2^{d-v})$ in total
variation by odd slopes. Thus both counts gained are
$d/2+O(b^{0.45})$ outside errors smaller than every inverse
power of $b$. This preserves the ordering and survival on the
retained large gaps. As $b^{-0.68}=o(p_n)$, we obtain
$$
 W\Pr_X(A_X)\longrightarrow A,\qquad
 (B_+,B_-)\mid A_X\ \Longrightarrow\ (G+R,G-R),\qquad
 B_i=\frac{2J_m(y_i)-m}{W}.                                    \tag{3}
$$
For both rows $\mathbb E_X[|B_i|^q\mid A_X]=O_q(1)$ for
every fixed $q>0$. Indeed first truncate $|B_i|$ at $2\ln B$.
By (2) and $m=O(B)$ this costs $o(1)$ in conditional moments.
For the truncated moment the comparison error after division
is $O_q(b^{-0.18}(\ln B)^q)$. In the restart the moment on
survival is bounded by the dyadic estimate on all fair
$S_n$ and the two marginal count bounds over the delay.
No quantitative rate for discarding small gaps is needed here.

## 3. Labels, bounded visits, and cycle phases

For fixed $K$ record the first site in $[1,K]$, or the component
on a miss. The label determines the component in either case.
These labels have a limiting probability law on the integers
through $X$ and the same law on each octave. For the hit
probabilities and component masses use
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
Subtract the finitely many hit masses from their respective
components to get the miss masses. The resulting masses sum
to one, so the convergence is in total variation.
By (2) we can read both labels at $m$ with error $o(1/W)$
in the original experiment. In the restart no bounded site
can be reached during the $d$ steps, by $Tz\ge z/2$.

Restrict as above to retained surviving histories with
$g\ge b^{0.48}$. Replace $I$ by a uniform integer $U$ from
$0$ through $3^g-1$ independent of $Y$. For each fixed $U$
the two upper sites differ by the shift $I-U$ of log size
$O(b^{0.54})$. The low $\lfloor v/3\rfloor$ bits of the
new upper site are uniform up to $O(2^{-2v/3})$. Thus L14135
gives agreement of site and count by this many additional
steps except at cost $O(b^{-0.18})$ per history. Both paths
stay above every fixed bound during this time because both
initial sites are at least $2^{v-1}$ for large $v$. Consequently
the replacement preserves labels and subsequent visits with
their counts, up to this error. This comparison is used
after replacing the scaled counts at $m$ by those at $n$
and dropping the survival test at $m$ on these histories.
It need not preserve the exact observations at $m$.

Up to the two incomplete endpoint cells at cost $O(2^{-v})$,
the randomized pair is
$$
 (\lfloor2^v z\rfloor,\lfloor2^{v+\theta g} z\rfloor)
       \quad\text{for }z\text{ uniform in }[1,2).
$$
Here $g/\sqrt v\to\infty$ and $g\le2v^{0.6}$. Thus
`lem_separated_scales` in `shifts_and_residues.tex` on
$[1,2]$ with translation zero gives $o(1)$ for the product
mean of any two centered label indicators. This uses the
finite-place Subspace Theorem. The marginal limits give the
independent product law, uniformly along the retained
histories. Truncate to a finite set of labels of arbitrarily
high limiting mass. The law therefore holds jointly with (3),
independently of $(G,R)$, in the order of the two counts.

For either row, at residual height $v_i=B-n+\theta p_i$,
`pair_law_visit` in `pair_law.tex` gives a visit to
$[1,K_\eta]$ at elapsed time $v_i/\gamma+O_\eta(\sqrt{v_i})$
with count $v_i/(2\gamma)+O_\eta(\sqrt{v_i})$, at probability
at least $1-\eta$. This estimate uses the tilted minimum law
and timing of
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]].
At a minimizing date $t$ the preceding site at distance $l$
is at least $2^{l/16}$ times the minimum, so the log correction
before it is bounded. The product identity gives the indicated
count from the date and height. Restricting from an initial
segment to an octave costs a bounded factor.
The visit is after the delay and after the time allowed
for the shift comparison. Moreover,
$$
 p_i+\frac{v_i}{2\gamma}
    =\frac{B+2p_i-n}{c}
    =j_i^*+o_{\Pr}(W),\qquad
 j_i^*=\frac N2+\frac{W B_i}{c},\qquad \sqrt{v_i}=o(W).
$$
The second equality uses the marginal count estimates over
the delay and $B/c=N/2+O(1)$. By a union bound and the
cutoff comparison, for
each $\epsilon>0$ the conditional probability on $A_X$ of
both rows visiting $[1,K]$ after $m$ with counts within
$\epsilon W$ of $j_i^*$ tends to one in the order first
$\liminf_{X\to\infty}$ and then $K\to\infty$.
The event uses only records from $m$ onward.

We also need **one** cycle phase at a time, given the two
components and the limiting count variables. Fix a periodic
component $C$, an odd site on its cycle, and a nontrivial
$q_C$th root of unity $\omega$. Let $f(y)$ vanish off $C$
and on it equal $\omega$ to the power of the odd count to
that site. The count is well defined modulo $q_C$. Then
$$
 f(2y)=f(y),\qquad f(2y+1)=\omega f(3y+2).
$$
Advancing to $m$ or restarting at $n$ adds the known count
to the exponent. The shift comparison above preserves this
phase by agreement in both site and count.

In the two floors of the last display involving $z$, take
$f$ on either row and an ordinary component indicator on the
other. Denote the product mean by $M(v,g)$. For a single
floor $y$ at either height the values of $f$ at $2y+1$ and
$2y$ agree with probability $1-o(1)$ by L14135 with a fixed
shift. Indeed on all integers of a comparable interval
disagreement in site or count after a quarter of the log
height has probability $O(v^{-1/2})$ by counting full low-bit
periods, and restriction to multiples of two costs a bounded
factor. The same argument compares $3y+2$ with $3y$ and
handles the bounded errors of flooring at twice or three
times the scale. It applies also to the ordinary indicator,
with $\omega=1$. Thus
$$
 M(v+1,g)=M(v,g)+o(1),\qquad
 M(v+\theta,g)=\omega^{-1}M(v,g)+o(1).
$$
Take fixed positive integers $k,l$ with $k=1\bmod q_C$ and
$k\theta-l$ arbitrarily small in absolute value, possible
by irrationality. Iteration compares $M(v+k\theta,g)$ and
$M(v+l,g)$ with $\omega^{-1}M(v,g)$ and $M(v,g)$ respectively.
Changing $z$ by the factor $2^{k\theta-l}$ shows their
difference is $O(|k\theta-l|)$ by the interval endpoints
and the change of density. Letting $v$ grow first proves
$M(v,g)=o(1)$. All bounds are uniform on retained histories,
so a known phase from the prefix has no effect on the limit.
Finite Fourier inversion gives a uniform phase on the chosen
cycle, jointly with (3) and the two components. No independence
of two cycle phases is needed.

## 4. The initial angle

The preceding joint limits on $A_X$ can each include
$t=\log(x/X)$ as an independent variable with density
$(\ln2)2^t$ on $[0,1]$. To see this, replace $X$ by $aX$
for fixed $a>0$. The date $m$ changes by $O_a(1)$. Within
the rescaled octave the survival events at either date
differ by $o(1/W)$ in probability. Indeed one can sandwich
both dates between the dates at $aX$ shifted by a fixed
integer in either direction. The proof of (3) applies
unchanged to these dates since $n=m-d$ still lies in the
permitted range. The scaled counts change by $o(1)$ and
their ordering changes only on a set of vanishing conditional
probability by (1). All labels and phases here refer to the
original starts.

For $1<s<2$ subtract the sums over the octaves starting at
$X/2^l$ from the sums over those starting at $sX/2^l$, for
$1\le l\le H$. This gives the sum on $[X,sX)$ less that on
$[X/2^H,sX/2^H)$. For any bounded test restricted to survival,
the latter remainder, multiplied by $W/X$, costs $O(2^{-H})$
after the limit in $X$, by comparison with its full octave.
Letting $H$ increase gives the factor $s-1$ on $[X,sX)$,
as claimed. This argument applies to each fixed list of labels
and to the single phase just considered.
