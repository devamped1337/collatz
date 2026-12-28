---
name: theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart
desc: |
  Replacing a fair prefix by an integer experiment costs a summable
  error. Most integers visit a bounded set near the drift date.
  Widely separated counts then preclude agreement with high probability.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart

***

## Experiments on a prefix tree

Use the notation and arithmetic hypothesis of
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]].
Start with $x$ uniform on the integers of an interval $\mathcal J$
of length $2^B$, and two rows $x_i=3^{d_i}x+b_i$ with integral
$b_i$, $d_i\ge0$ integral and $\min d_i=0$. Start count $i$ at
$d_i$. For a length $t$ fair prefix of $x$ use
$$
 j_i=J_t(x_i),\quad p_i=d_i+j_i,\quad
 w_i=B-t+\theta p_i,\quad w=\min_i w_i,\quad
 g=|p_1-p_2|,\quad r(w)=\lfloor w/4\rfloor .
$$
The two real intervals at this node are
$$
 \mathcal J_i=2^{-t}3^{j_i}(3^{d_i}\mathcal J+b_i)+U_i
$$
with the word offsets. Use the lower adjusted count, settling ties
in a fixed order. Draw an integer uniformly from that interval,
and take the other site to be $3^g$ times this integer plus the
ordered intercept. That intercept is integral, as in
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, part 1]].
This defines a new experiment at each node. The original integer
sample conditioned on the prefix can still have a residue restriction.

Suppose the fair tree stops almost surely and $w\ge R$,
$g\le3w^{0.61}$ through the stop, $R$ sufficiently large. The
probability of eventual agreement at equal adjusted counts in
the original integer experiment differs from its average over
the stopped experiments by $O_C(R^{-C})$ for every fixed $C$.
If all sites at every node are at least $2^{w-2}$, this holds in
total variation jointly with the labels of the card, adding the
prefix clock readings at the stop. The same proof works for any
fixed positive lower constant in place of $1/4$.

Indeed split the lower integer by parity. Either choice has mass
$1/2+O(2^{-w})$ and determines both parities. For parity $e_i$
the two updated slopes in the old lower integer are
$3^{p_i+e_i-\min_j p_j}/2$. Write $a=0$ or $1$ for the increase
of the minimum count. The new lower site has slope $3^a/2$ and
is uniform on its new interval in one class modulo $3^a$, by
mapping the full progression of step two. This also covers a
change of order. Put $w'=w-1+\theta a$. If $a=1$, use
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|odd residue erasure]]
at delay $r(w')$. The slopes $1,3^{g'}$ meet the hypothesis,
for instance with $\rho=0.8$. Thus we may replace the class by
the full child experiment at cost $O_C(w^{-C-2})$ for records
determined by the sites and counts from that delay onward.
Eventual agreement is such a record by persistence. Under the
site condition a fixed finite set cannot be reached through the
delay since $Tz\ge z/2$. Components are unchanged by advancing,
and elapsed clocks add to the readings.

Each $w_i$ is a walk of mean increment $-\gamma$ with independent
increments $-1+\theta e$ for fair bits $e$. Its expected number
of visits to any interval of length one is bounded absolutely.
After the first visit a return $l$ steps later has probability
$O(\exp(-c l))$ by a binomial tail. The same occupation bound
up to a factor two holds for $w$. Hence the expected sum of local
errors on the fair tree is $O_C(R^{-C})$. Telescope first on a
truncated tree and let the truncation increase. The estimates
are uniform over tests of the indicated records.

## Offsets and bounded visits

For either row and any interval $J$ of length one,
$$
 \sum_{t\ge0}\mathbb E
   [\mathbf 1_{\{w_i(t)\in J\}}\sqrt{U_{i,t}}]\ll1 .
$$
Expand $U$ by its recursion $U\mapsto(3^e U+e)/2$ and use
subadditivity of the square root. The term from an addition $l$
steps before the terminal date is bounded by the product of the
last $l$ factors $\sqrt{3^e/2}$. Fix these bits while summing over
$t>l$. The earlier height lies in a translate of $J$, so the
occupation bound just proved applies. The mean product is
$((1+\sqrt3)/(2\sqrt2))^l$, summable in $l$. In particular the
mean square root of the offset at a first downward crossing of
a fixed level is bounded since the overshoot is at most one.

Fix $\eta>0$ and $0<c<C$. For an integer $y$ uniform on an
interval of length $2^b$ in $[c2^b,C2^b]$, with probability at
least $1-\eta$ there is a date $t$ satisfying
$$
 T^t y\le K_\eta,\qquad
 |t-b/\gamma|+|J_t(y)-t/2|\le M_\eta\sqrt b
$$
for all large $b$, with constants allowed to depend on $c,C$.
Use identical rows and stop when the height first reaches
$R+1$ or less for large fixed $R$. The stopping height belongs
to $[R,R+1]$. By the maximal inequality for the centered count
through $\lceil2b/\gamma\rceil$ the time and count meet the
displayed tolerances with arbitrarily high probability for large
$M_\eta$. Indeed on a deviation bound $M\sqrt b$ the height
stays within $\theta M\sqrt b$ of $b-\gamma t$ through that date.
The offset is bounded in probability by the preceding estimate.
The whole stopping interval is thus bounded in probability.
After a further $r(w)$ dates the time and count have changed
by bounded amounts and the site is still bounded in probability.

At a node test for existence of such a visit at least $r(w)$
dates later with time and count measured from the root. The
test at a child implies the parent test since $1+r(w')\ge r(w)$.
It can be transferred at the child with the local error above.
Sum the one-sided comparison up the tree. Choose $R$ so the
total error is below $\eta/3$, then choose $K_\eta,M_\eta$ large.
This proves the visit assertion. It gives no conclusion for an
individual orbit.

## A gap larger than the fluctuations

Let the lower site be uniform in an interval of length $2^w$,
the upper $3^g$ times it plus an integer, and give the upper
count initial advantage $g$. Suppose both intervals lie between
fixed positive multiples of their own lengths. If
$g/\sqrt w\to\infty$ and $g=o(w)$, then the probability of
permanent disagreement tends to one.

The lower row has the bounded visit just proved. Add an independent
uniform integer in $[0,3^g)$ to the upper site, making it uniform
in its real interval up to $O(2^{-w})$ endpoint cost. Given that
integer the original upper site's low $r(w)$ bits are within
$O(2^{r(w)-w})$ of uniform by its odd slope. The
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|translation bound]]
couples the original and perturbed sites at equal count by
date $r(w)$ except on probability $O(\sqrt{(1+g)/w})$.
The required visit near $(w+\theta g)/\gamma$ lies later.
Thus both visit conclusions hold together outside probability
$2\eta+o(1)$.

Write $t_A,t_L$ for upper and lower visit dates, $j_A,j_L$ for
their unadjusted counts and $z_A,z_L$ for the bounded sites.
We have
$$
 \Delta=t_A-t_L=\theta g/\gamma+O_\eta(\sqrt w),\qquad
 g+j_A-j_L=\Delta/\theta+O_\eta(\sqrt w).
$$
If the pair coalesces, the two bounded sites have a common tail.
On a nonrepeating tail the difference of travel times to a common
site is fixed, since two different differences force a repeated
site. Finitely many bounded pairs give a bounded $\Delta$ in that
case, impossible here. On a periodic tail the count from either
site for $s$ further steps is $p s+O_\eta(1)$ with the same
cycle frequency $p<1/\theta$. Indeed the positive additive term
in the return formula forces the cycle multiplier below one.
A positive cycle must have an odd step. Agreement at every late
date forces $g+j_A-j_L=p\Delta+O_\eta(1)$. There are only
finitely many cycles reachable from the bounded sites, so this
too is impossible for large $w$. Let $\eta$ decrease to zero.
