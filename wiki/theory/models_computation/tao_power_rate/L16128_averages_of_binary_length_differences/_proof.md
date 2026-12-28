---
name: theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/_proof
desc: |
  Replace a finite list of random translates by Gaussian
  thresholds, starting with the largest window. Control the
  cost of finite sampling by a survival estimate. For the
  smaller scale clip before averaging and bound the loss on
  just one side of the cut.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/_index|the averaging laws]].
All integer family comparisons use the arithmetic hypothesis
of that card. Write $J_t$ for the odd count before date $t$,
and call $(T^t,J_t)$ the record.

## 1. A fixed number of translates

Keep $r$ fixed. Take deterministic integers $k_0=0$,
$0\le k_i\le H$ for $1\le i\le r$. On common fair low
bits of $U$ put $J_i(t)=J_t(U+k_i)$. For nonempty proper
subsets $F$ of the indices define
$$
 \begin{aligned}
 c_F&=\lim_{t\to\infty}\mathbb E
         (\min_{i\in F}J_i(t)-\max_{i\notin F}J_i(t))_+,\\
 b_i(F)&=\mathbf1_{\{i\in F\}}-\mathbf1_{\{0\in F\}} .
 \end{aligned}
$$
The first quantity integrates the probability that the counts
strictly above a real threshold have index set $F$. Here and
below the limit defining each width holds the shifts fixed.
Identify duplicate rows, restoring their copies in all
observations. A pattern splitting duplicates has zero width.

Let $m=\lfloor(B-B^{9/10})/\gamma\rfloor$.
By [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
the widths exist. Their sum $C$ is the limiting expected
count range. It is $O_r(\sqrt h)$ by the sum of the pair
distances to the center, using
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, Section 1, (3)]].
For at least two distinct rows the mass of more than one
record at $m$ is asymptotic to $2C/\sqrt{\pi N}$.
On that event there are typically two records, the higher
count group has probabilities $c_F/C$ up to vanishing
variation error, and the two component labels have
independent natural laws in the limit, independently of
the split. Indeed the mass asymptotic at $m$ also holds
for permanent disagreement, so either conditioning can be
used. The hypotheses hold since $r$ is bounded and
$1+\log(1+H)=o(N)$.

Put $D_i(\alpha)=D(k_i,\lfloor\alpha N\rfloor)$ on $[a,b]$.
For uniformly bounded, uniformly equicontinuous functionals
$\Psi$ of the $r$ functions in the supremum metric with
$\Psi(0)=0$ we obtain
$$
 \sqrt{N/h}\ \mathbb E_x\Psi((D_i/N)_i)
 =\frac2{\sqrt{\pi h}}\sum_F c_F\,\mathbb E
    \Psi\big((\gamma(2\alpha-1)(A-A')b_i(F))_i\big)+o(1).       \tag{5}
$$
Indeed, $R^{J_t(y)}(y)=2^t T^t y$ by the step recursion.
Therefore rows agreeing at $m$ have identical lengths from
their common count on. By the
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/observations|one-date comparison in L15410]]
each count at $m$ lies within $B^{3/5}$ of $m/2$ outside
probability $O_D(N^{-D})$ for every fixed $D>0$, using
binomial tails. Thus these counts are below $\lfloor aN\rfloor$
apart from a negligible set. On survival,
[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413, Section 3]]
gives, for both representatives $y$ and their own slopes
$A_y$, uniformly through $j\le bN$,
$$
 F_j(y):=\log(R^j(y)/(3^j y))=
  2\gamma A_y(j-j_y^*)_++o_{\Pr}(\sqrt N),\qquad
 j_y^*=N/2+(J_m(y)-m/2)/\gamma.                               \tag{6}
$$
The initial logs differ by $o(1)$, and flooring costs at
most one in each entry. This proves (5), including the
zero case of a single distinct row. The tests need only
be bounded and equicontinuous on a fixed bounded ball
since $3y\le R(y)\le4y$. The error is uniform by taking
arbitrary sequences of shifts. By L15413 the slope of the
component of one is one and all other slopes are at most
$\log(10/9)/(2\gamma)<1$. The
[[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|positive densities in L15411]]
therefore give the asserted equivalence for $V_p$.

## 2. Counts in the last relevant block

Now draw the shifts independently of one another and $U$
using the laws in (1) of the card. Reindex laws freely to
allow repeated samples of one law. Pass to any subsequence
with $s_i\to t_i$ and set $s_0=t_0=0$. For independent
standard normals $G_i$ independent of $W$ set
$$
 Y_i=W_{t_i}+\sqrt{t_i}\,G_i .
$$
We show that
$$
 \frac{2\sqrt\gamma}{\sqrt h}\mathbb E_k c_F
  \ \longrightarrow\
 \int_{\mathbb R}\Pr\big(\{i:Y_i>z\}=F\big)\,dz .              \tag{7}
$$
Group indices by equal limits $t_i=t$, giving each group
the date
$$
 n_t=\left\lceil\frac{h\max_{i:t_i=t}s_i+h^{3/4}}{\gamma}
                                                    \right\rceil .
$$
These dates are eventually strictly ordered by $t$.

For any two rows from groups up to $t$, at $n=n_t$ their
expected absolute gap differs from its limit by
$O(\sqrt{\log(2+h)})$ uniformly in the allowed shifts.
Indeed, order the sites as $u,3^g u+I$ by counts. In the
word formula $T^n y=3^{J_n(y)}2^{-n}y+V$, the nonnegative
offset has mean $n/4$ by the update $V\mapsto(3^e V+e)/2$
for a fresh fair parity $e$. Each row reads fair parities
because it has odd slope in the unread quotient. Outside
probability $O(h^{-4})$ both offsets are below $h^6$
and both counts within $h^{2/3}$ of $n/2$. Cancelling
the common starting variable gives
$$
 \frac{|I|}{1+3^g}
 \le 2h^6+2^{-\gamma n+\theta h^{2/3}}\max(k_i,k_j)
 \le 2h^6+1.
$$
Earlier groups have smaller exponents eventually. Everywhere
$\log(2+|I|)=O(h)$ by the word formula. At the restart the
remaining limiting expected absolute gap exceeds $g$ by
$O(\sqrt{\log(2+|I|/(1+3^g))})$ by L15406, proof (3),
since $I$ is integral. Averaging proves the assertion.

For one row with $t>0$ take two independent shifts $k,k'$
with its law, on the same $U$. The probability of any
specified difference is at most $2^{-th+o(h)}$ by the
atom bound. For fixed $0<v<1$, the
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|translation count in L15406]]
at $X=2^{th}$ gives at most $2^{v^2th+o(h)}$ signed integer
differences with limiting mean absolute gap at most
$v\sqrt{th/(\pi\gamma)}$, including zero. The two signs
have equal distances by translation invariance. Use the
restart estimate and let $v\uparrow1$ to obtain
$$
 \mathbb E|J_n(U+k)-J_n(U+k')|\ge(1-o(1))\sqrt{n/\pi}.
$$

Given $U$, let $F_U$ be the distribution function of
$J_n(U+k)$. Its expectation $F_n$ is the binomial distribution
function for $n$ fair bits. For two independent binomial
counts the mean absolute gap is $(1+o(1))\sqrt{n/\pi}$,
by the normal limit and bounded second moments after
scaling. Subtract the last displayed expectation from this
independent mean. Counting the integer thresholds crossed
gives exactly $2\sum_l\mathbb E(F_U(l)-F_n(l))^2$. Indeed
each conditional crossing probability is
$2F_U(l)(1-F_U(l))$. It follows that
$$
          \mathbb E\sum_l|F_U(l)-F_n(l)|=o(\sqrt h).          \tag{8}
$$
Use Cauchy–Schwarz for $|l-n/2|\le D\sqrt n$ with $D$
fixed and sum both binomial tails in expectation outside
this range before increasing $D$. Matching quantiles makes
the left side exactly the expected distance between the
count and a binomial independent of $U$, since at each
threshold their two events are nested. The actual counts
in the group are independent given $U$ and the earlier
shifts. Thus they can all be replaced at this cost using
independent uniform quantiles. At $t=0$ set each count to
$n_0/2$ instead, at cost $O(\sqrt{n_0})=o(\sqrt h)$.

## 3. Moving the common threshold

At a group date $n$ order all the rows present so far by
their counts. Hold the shifts fixed. At a later deterministic
date $l$ each count has gained a marginally fair binomial
increment conditional on the first $n$ bits. Replace all
these increments by **one** independent common binomial.
We only compare probabilities of threshold patterns integrated
over the real threshold.

For two indices in initial order let $D_j$ be their second
count minus first at date $j$. It is a signed martingale in
the common input bits. For a threshold at date $l$, integrate
the probability that the first row alone exceeds it.
Conditional on the prefix this equals
$$
 \mathbb E_n(-D_l)_+
 =(\mathbb E_n|D_l|-D_n)/2\le(\psi-D_n)/2,
$$
where $\psi$ is the limiting conditional mean absolute gap.
Summed in expectation over the ordered pairs this is
$O_r(\sqrt{\log(2+h)})$ by Section 2, bounding each by
the corresponding unordered pair's excess. For each fixed
threshold the common increment preserves all bit marginals
and produces an ordered string. A nonconstant ordered pattern
has indicator equal to the difference of the two adjacent
bits at its boundary on ordered strings. The constant patterns
use one end bit or its complement. Thus each pattern
probability changes by at most twice the original inversion
probability, since the formula is exact off inversions.
The same integrated bound holds when intersecting with
patterns of independent additional rows or translating the
threshold by an independent common increment.

First make this replacement between the last group date
and an arbitrarily late terminal date for all rows. The
common increment disappears by translating the integral.
The bound is uniform in the terminal date, so pass to
the limiting widths. Now replace the last group's counts
at their group date by fresh binomials via (8), since
changing one count by $v$ alters the integrated indicator
by at most $|v|$. These replacement counts are independent
of all earlier data. Apply the common increment comparison
to the earlier rows over the preceding interval and repeat.
This order is necessary because later actual counts can
depend on the same bits as earlier increments.

Up to $o(\sqrt h)$ in each expected width the resulting
model starts every row with an independent binomial at
its group date (deterministic half at group zero) and
adds common independent increments over subsequent intervals.
Center all final values by the same half-date and multiply
by $2\sqrt{\gamma/h}$. By the binomial normal limit and
independence, the joint limit is
$\sqrt{t_i}G_i+\widetilde W_{t_*}-\widetilde W_{t_i}$ with $t_*=\max t_i$
and a standard Brownian motion $\widetilde W$ independent of the $G_i$.
Subtract the common $\widetilde W_{t_*}$ and use symmetry of $-\widetilde W$.
The integrated indicator of a proper pattern is a positive
part of a difference of order statistics. It is continuous,
translation invariant, and bounded by the range. Bounded
second moments justify taking expectations. This proves (7).

## 4. Approximation by sampling

Use the measure $\mu=\sqrt{N/h}\Pr_x$, whose total mass
grows. Given any independent shift law on the integers from
zero to $H$, let $q_x$ be its probability of disagreeing
with the center in record at $m_0=\lfloor B/2\rfloor$.
On agreement all the contrasts on our date range vanish.
For any fixed $\eta>0$,
$$
                       \int q_x^\eta\,d\mu\ll_\eta1.          \tag{9}
$$
Indeed, sample $l$ independent shifts from this law. The
chance of any disagreement is $\mathbb E_x(1-(1-q_x)^l)$.
After fixing those shifts apply
[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_index|the arbitrary-set bound of L15390]]
to the distinct shifts including zero, with bit length
$\lceil\log(H+1)\rceil$ and date $m_0$. It gives
$O(\sqrt{h\log(2l)/N})$ on fair bits, also trivial if
all shifts vanish. The event is determined by $m_0$
bits since the unread slopes agree at a count tie.
The octave adds $O(2^{m_0}/X)$ by counting residues.
Taking $l=2^j$ therefore gives
$\mu(q_x\ge2^{-j})\ll\sqrt{1+j}$, and summing dyadically
proves (9).

For (1), take $M>0$ bounding $\sum|c_i|$. Draw an index
with probabilities $|c_i|/M$, using a dummy zero term
to fill the remaining probability, then draw its shift.
Return $M\operatorname{sgn}(c_i)D_i(\alpha_i)/N$. The mean
given $x$ is $S/N$ and the second moment is $O(q_x)$
for the mixed shift law. For the average of $r$ independent
draws given $x$, the integral of the $p$th power of its
absolute error is $O(r^{-p/2})$ by conditional variance
and (9). Its $p$th absolute moment against $\mu$ is uniformly
bounded since one draw is bounded and nonzero with probability
at most $q_x$. For $p\le1$ use subadditivity and for $p>1$
the norm triangle inequality to pass from the sampled moment
to the desired one as $r\to\infty$.

For fixed $r$, (5) and (7) evaluate the sampled moment.
To justify uniformity, pass to any converging tuple of
radii, signs, and times. The tests have a uniform modulus
in the bounded function arguments and on the limiting
linear profiles vary continuously with the times. The
expected Gaussian widths are continuous in the radii
by a common realization and bounded second moments.
Compactness thus gives a uniform error. Pass on a subsequence
to a weak limit of the index law on radius, sign, and
time with a dummy point. Its projection weighted by
$M\operatorname{sgn}(c_i)(2\alpha_i-1)$ equals $w$.

Combining the factors $2/\sqrt{\pi h}$, $\sqrt h/(2\sqrt\gamma)$,
and $\gamma^p V_p$ leaves $c_p$. The remaining factor is
the integral over $z$ of the expected $p$th absolute power
of the average of $r$ draws of
$$
 M\operatorname{sgn}(c_i)(2\alpha_i-1)
                 (\mathbf1_{\{Y_i>z\}}-P_0(z)),
$$
using the limiting index law. Given $W,z$, fresh normal
variables make the draws independent with mean
$\int(P_s(z)-P_0(z))\,dw(s)$. If $Q$ is the conditional
probability that a draw differs from zero, then
$\mathbb E_W Q\le\Pr(\sqrt2|G|\ge|z|)$ since $t_i\le1$.
The conditional moment of the average is
$O(Q^{\min(1,p)})$ by boundedness and concavity for $p<1$.
This is integrable after averaging over $W$ by the Gaussian
tail. The law of large numbers and dominated convergence
give (1) and finiteness, with the same answer on every
subsequence.

For (2) use two conditionally independent draws at $s,t$,
even when $s=t$. The integrated inner product of the two
threshold displacements has expectation
$$
 \tfrac12\mathbb E\left(|Y_s|+|Y_t|-|Y_s-Y_t|\right)
              =\frac{\sqrt{\min(s,t)}}{\sqrt\pi}.
$$
Indeed the signed displacements are indicators of oriented
intervals from zero, and the three variances are $2s,2t$,
and $2\max(s,t)$. Integrate against both copies of $w$ and
write $\sqrt{\min(s,t)}$ as the integral of
$\mathbf1_{\{u\le s,\ u\le t\}}$ against $d\sqrt u$.
Fubini holds also for total variation by the bounded expected
lengths. Zero squared norm implies $w([u,1])=0$ almost
everywhere for $u>0$, hence everywhere there by left
continuity. Every $I_p$ has the same zero set.

## 5. Optimizing the weights

For each shift take the interval of possible contrasts
divided by $N$, with endpoints the minimum and maximum
over the date range. Splitting its mass between two dates
realizes the entire interval. The feasible averages form
an interval by convexity. Its left endpoint is the mean of
the bottom fraction $1/K$ of the left endpoints, splitting
an atom if necessary. Indeed one can move weight toward
smaller entries until each earlier entry has weight $K/H$.
Likewise its right endpoint is the top $1/K$ mean of
the right endpoints. The distance from zero to this interval
equals $R_K/N$.

Replace the uniform shift law by $r$ uniform independent
samples and use the same fractions, treating repeated
draws as separate observations. For either endpoint let
$F$ and $F_r$ be its actual and empirical distribution
functions given $x$. Its trimmed mean changes by at most
$K\int|F_r(v)-F(v)|\,dv$ since the integral is the mean
absolute quantile difference by Fubini. By the integral
triangle inequality the conditional second norm of this
bound is at most
$$
             K r^{-1/2}\int\sqrt{F(v)(1-F(v))}\,dv
                         \ll K\sqrt{q_x/r}.
$$
Here $q_x$ uses the uniform law on $1,\ldots,H$. The support
is bounded and the atom at zero has mass at least $1-q_x$.
The distance from zero is Lipschitz in the endpoints.
Consequently (9) justifies the sampled moments as in
Section 4. The same argument works for any uniformly
bounded clipped contrasts that vanish on agreement.

At fixed $r$ the sampled test is uniformly continuous in
the functions under the supremum metric. In (5) and (7)
all sampled radii equal one. Every nonzero limiting contrast
has the same sign, and the smallest magnitude over dates
is $\gamma(2a-1)|A-A'|$. If a fraction $d$ of the sample
is opposite the center, the smallest forced weight on
that fraction is $(1-K+Kd)_+$ and is attainable. Given
$W,z$, as $r$ increases, $d$ tends to $|P_1(z)-P_0(z)|$.
The bound $(1-K+Kd)_+\le d$ gives the same Gaussian
domination as before. Integrate and use symmetry about zero
to get (3). The integrand is strictly positive in expectation
at each fixed $z$ since a normal has unbounded support.
As $K\to\infty$ the integral tends to zero by domination
and $\Phi(G-z)<1$ almost surely. Comparison with every
fixed cap proves the assertion for $K_X\to\infty$.

## 6. Arrival counts after clipping

If $V_{1/2}>0$, (3) makes the left side of (4) infinite.
Thus assume every start visits one. Set
$\delta_k(\alpha)=D(k,\lfloor\alpha N\rfloor)/\sqrt N$
and $[v]_J=\max(-J,\min(J,v))$ for $J>0$. Write
$$
 Z_J=\left(-\sup_\pi\sum_{k,j}\pi(k,j)
                    [D(k,j)/\sqrt N]_J\right)_+,
$$
using the same admissible probabilities. We show
$$
 \lim_X\int\sqrt{Z_J}\,d\mu=
 \frac{\mathbb E\sqrt{\min(J,\sqrt2\,Y)}}{2\sqrt{\pi\gamma}}\,
                             J_{1/2,K}.                       \tag{10}
$$

Use the fixed-family comparison of Section 1 on clipped
contrasts. With
$\beta_y=(J_m(y)-m/2)/\sqrt N$, (6) now reads
$$
 F_j(y)=2\gamma(j-N/2)-2\sqrt N\,\beta_y+o_{\Pr}(\sqrt N)
$$
on survival throughout the range of dates, since both
slopes are one and the predicted counts are below the
range with high probability. On survival the higher minus
lower count at $m$ divided by $\sqrt{N/2}$ tends to $Y$
independently of the cut, by the endpoint law in L15410.
Thus in (5) the clipped profiles on this scale are
$-\min(J,\sqrt2\,Y)b_i(F)$. There is no need to center
the two arrival counts separately in their limit.

The upper trimmed endpoint with negative part uses only
cuts with the center on the lower side. In (7) these have
$z>0$ up to a null set. The calculation of Section 5 at
$p=1/2$ now gives just this half of the integral, with
factor $1/\sqrt{\pi\gamma}$ before the clipped moment.
This proves (10).

## 7. Removing the clip on one side

Call a shift active if its record differs from the center's
at $m_0$ and either the records still differ at $m$ or
one of the two counts at $m$ exceeds $\lfloor aN\rfloor$.
All other contrasts vanish identically on the range.
Write $q'_x\le q_x$ for the fraction of active shifts
under the uniform law.

For either $y=x,x+k$, every $v\ge1$, and every fixed $D>0$,
uniformly for $1\le k\le H$,
$$
 \Pr_x(k\text{ active},\ |\beta_y|>v)
 \ll\sqrt{h/N}\,e^{-c v^2}+O_D(N^{-D}) .                      \tag{11}
$$
Here and below $c$ denotes a positive constant that may
decrease. Discard excessive counts and use the one-date
comparison of L15410 at $m$ for the joint counts and
record inequality. On fair bits divide the dates at
$t_l=\lfloor m2^{-l}\rfloor$ down to the first zero.
By [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
survival to $t_{l+1}$ has probability
$O(\sqrt{h/N}\,2^{l/2})$, also valid at the final zero.
Given that prefix the next marginal gain in either count
is binomial. To exceed $v\sqrt N$ in absolute centered
count, some interval must exceed
$v\sqrt N(1-2^{-1/4})2^{-l/4}$ in absolute centered gain.
Multiply the survival bound by the binomial tail
$O(\exp(-c v^2 2^{l/2}))$ and sum to obtain (11).

We also need an upper bound without any conditioning on
survival. The single-row estimate (2) in
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/pair|L15487, pair estimates Section 2]]
supplies an odd count $j_0$ with $F_{j_0}(y)=o(1)$ and
$$
 2\gamma(j_0-N/2)=2\sqrt N\,\beta_y+O(B^{19/40}),\qquad
 |2J_m(y)-m|\le\sqrt B\ln B
$$
outside probability $O_D(N^{-D})$ for every $D>0$.
The statement for a uniform octave applies to $x+k$ at
additional cost $O(H/X)$ by translation. Thus
$j_0\le\lfloor aN\rfloor$ eventually. Since each step adds
at most $\log(4/3)=2\gamma$ to the correction, throughout
the date range
$$
 F_j(y)\le 2\gamma(j-N/2)-2\sqrt N\,\beta_y+O(B^{19/40}).       \tag{12}
$$

For $L\ge1$ let $E_L$ be the event that the center fails
$F_j(x)\ge 2\gamma(j-N/2)-L\sqrt N$ at some allowed date.
Then
$$
               \limsup_X\int q'_x\mathbf1_{E_L}\,d\mu
                                      \ll e^{-cL^2}.          \tag{13}
$$
Indeed for each active pair discard excessive counts as
above. On survival to $m$ use (11) to impose
$|\beta_x|\le L/4$ for $L\ge4$. The conditional profile
error in (6) tends to zero in units of $\sqrt N$, uniformly
by its sequence formulation. The survival probability
is $O(\sqrt{h/N})$ by the width bound in Section 1.
Average over $k$ to get (13), using the same survival bound
alone for bounded $L$.

On $E_L^c$ set
$$
 u_k=\left(\sup_{\alpha\in[a,b]}\delta_k(\alpha)-8L\right)_+,
 \qquad U_L=H^{-1}\sum_{k=1}^H u_k.
$$
For the shifted row (12) gives
$\sup_\alpha\delta_k(\alpha)\le L+2|\beta_{x+k}|+o(1)$
there, up to the stated exceptional set, including the
bounded floor errors. Only active shifts contribute.
Integrating (11) over the tail and using
$|\delta_k|=O(\sqrt N)$ even on exceptions gives
$$
 \limsup_X\int_{E_L^c} H^{-1}\sum_k u_k^2\,d\mu\ll e^{-cL^2}.
$$
Indeed on the regular set the tail above $v\ge0$ for $u_k$
requires $|\beta_{x+k}|\ge(6L+v)/2$ for large $X$.
In the integral of $2v$ times this probability the polynomial
errors cost $O_D(N^{3/2-D})$ after rescaling.

Cauchy–Schwarz over the active shifts gives
$$
 \sqrt{U_L}\le(q'_x)^{1/4}\left(H^{-1}\sum_k u_k^2\right)^{1/4}.
$$
Use Hölder with exponents $4/3,4$ and (9) at exponent $1/3$
to bound its integral on $E_L^c$ by $O(e^{-cL^2})$ in upper
limit. On $E_L$, $\sqrt{Z_{8L}}\le\sqrt{8KLq'_x}$.
Interpolate $(q'_x)^{1/2}$ between powers $1/4$ and $1$
with weights $2/3$ and $1/3$. Equations (9) and (13) show
that the omitted integral of $\sqrt{Z_{8L}}$ tends to zero
as $L$ grows after $X$. This use of the active fraction
avoids a factor involving the total mass of $\mu$.

On $E_L^c$ the actual supremum of averages of $D/\sqrt N$
exceeds the clipped supremum by at most $K U_L$, by the
cap on each shift. The negative part of the actual supremum
bounds the minimum absolute average from below. Hence
$$
              \sqrt{R_K/\sqrt N}\ \ge\
                       \sqrt{Z_{8L}}-\sqrt{K U_L}.
$$
Integrate there, use (10), and send $L\to\infty$. Since
$d\mu=\sqrt{N/h}\,d\Pr_x$, this proves (4).
