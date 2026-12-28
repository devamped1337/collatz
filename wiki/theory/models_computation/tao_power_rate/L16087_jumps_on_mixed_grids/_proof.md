---
name: theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/_proof
desc: |
  Count the lifts of one signed numerator. Above a height
  threshold trit removal gives the integer count law.
  Below it the duration and the odd numerator at a
  prescribed count separate in first norm. Integrate
  the terminal sign along limiting count paths.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/_index|both comparisons in L16087]].
Write $\theta=\log_2 3$, $\gamma=1-\theta/2$, so
$2\gamma\ln 2=\lambda$. Keep $i/n\to\rho$ in $(0,1)$
and $v=1-\rho$. Write $p_t(q)=2^{-t}\binom tq$ with
zero off the row, $p=p_n(k)$, $m=n-i$ and $j=m-1$.
We also apply $T$ to signed rationals of denominator a
power of three, using parity modulo two. Let
$\sigma(x)=2[x\text{ odd}]-1$.

## 1. The signed numerator

Put
$$
 F(x)=p_i(k-J_m(x))/p,\qquad
 W(x)=F(x)-p_{i+1}(k-J_j(x))/p.
$$
With $q=J_j(x)$ the adjacent ratios give
$$
 W(x)=\sigma(T^jx)\frac{j-2q}{i+1}\,
                      \frac{p_{i+1}(k-q)}p.                   \tag{3}
$$
Indeed the ratios of $p_i(a-1),p_i(a)$ to $p_{i+1}(a)$
are $2a/(i+1),2(i+1-a)/(i+1)$ on its support. For
$a_m=(2J_m-m)/\sqrt n$ and $a_j=(2q-j)/\sqrt n$,
uniformly in $x$,
$$
 \begin{aligned}
 F(x)&=\rho^{-1/2}e^{-a_m^2/(2\rho)}+o(1),\\
 -\sqrt n W(x)&=\sigma(T^jx) B_\rho(a_j)+o(1),\qquad
 B_\rho(z)=\rho^{-3/2}z e^{-z^2/(2\rho)} .
 \end{aligned}                                                \tag{4}
$$
Stirling gives these estimates on bounded ranges of the
scaled deviations. The ratios of successive atoms outwards
from the center give $p_t(l)\ll t^{-1/2}e^{-c(2l-t)^2/t}$
for $t\ge1$. On the upper half multiply
$(t-l+1)/l\le\exp(-(2l-t-1)/t)$ from the central atom.
Symmetry gives the lower half. This handles the tails.

Represent $Ps-2^m a$ for the sampled start $s$ of the card
by $-QP/2<r\le QP/2$ modulo $QP$. For each $r$ there is
one $a$ per start with $s\equiv r/P\bmod 2^m$. The number
of balanced starts in this class is $2^i p_i(k-J_m(r/P))$.
Indeed adding $2^b$ keeps $b$ parities and adds $3^{J_b}$
to the endpoint. This proves by induction that $b$ parity
bits correspond bijectively to residues modulo $2^b$, and
lifts give all continuations. Hence, over that range of $r$,
$$
 nG_n(i,h)=\frac1{QP}\sum_{|r|>P/2}
       \frac{\pi F(r/P)}{|\sin(\pi r/(QP))|}.                 \tag{5}
$$
Use the same representatives at depth $i+1$. Replacing
the sine factor including $1/(QP)$ by $1/|r|$ costs
$O(1)$ for the level and $O(1/\sqrt n)$ for the
difference by (4). In particular the two limits we seek
use the harmonic sums divided by $n$, with tests $F$
and $-\sqrt n W$ respectively.

More precisely $F(r/P)$ has period $2^m$ and mean one
by parity coding and convolution. The test $W(r/P)$
has the same period and mean zero. Partial summation
therefore gives
$$
 \begin{aligned}
 G_n(i,h)&=\frac{2i\ln2}n+
 \frac1n\sum_{P/2<|r|\le P2^m}\frac{F(r/P)}{|r|}+O(1/n),\\
 n(G_n(i,h)-G_n(i+1,h))
   &=\sum_{|r|>P/2}\frac{W(r/P)}{|r|}+O(2^{-i}).
 \end{aligned}                                                \tag{6}
$$
For the first line the two outer harmonic tails have
mean contribution $2(i-1)\ln2+O(1)$ and the centered
partial sums are $O(2^m)$. For the second line the
discarded tail and the sine error each cost
$O(2^m/(QP\sqrt n))$. Indeed the centered partial sums
are $O(2^m/\sqrt n)$ and
$\pi/|\sin(\pi t)|-1/|t|$ extends with bounded variation
on $[-1/2,1/2]$. Sum the infinite series by increasing
absolute value.

Throughout we use octaves $Y<|x|\le2Y$, $x=r/P$,
on either sign. It suffices to compute the limiting
means for uniform sampling in each fixed subinterval
$L Y<x\le RY$ of such a signed octave, $L<R$, along
sequences with $\log_2 Y/n\to b$ in each open range.
Indeed bounded tests then have the same means with
normalized weights $1/|r|$, by step approximation.
The convergence to a continuous profile is uniform on
compact subintervals of each range by subsequences.
Each full octave has harmonic mass $\ln2+O(1/(PY))$ per
sign. Endpoint strips of width $\epsilon n$ in log radius
cost $O(\epsilon)+o(1)$ after division by $n$.
Consequently we integrate each profile over $0<b<1$
with factor $\ln2$ per sign, using (5).

## 2. Outer octaves

Take $2h/n\to u>0$ and a test of $J_t$ bounded by one
at $t=m$ or $j$. For $b>\gamma v$ its mean is the fair
binomial mean up to $o(1)$. For $u<v$ and $b>\gamma u$
its mean agrees up to $o(1)$ with the mean on ordinary
integer starts in the same real interval.

Here are the details. Split the initial interval by the
fractional part of $x$. Each class is a translated
integer grid. On such a grid in a half-open interval
of length $D$ use the two affine branches with fair
weights at a cost $O(1/D)$ for the parity probabilities.
The even branch gives a full translated grid in the
halved interval. The odd branch gives one class of
step three in the interval of length $3D/2$ obtained
by the odd affine map. Replace it by the full translated
grid in that interval for the remaining count. The cost is
$O_B((\log_2 D)^{-B})$ for every $B>0$ when $D$ is large.
Indeed a translated grid of odd denominator has the
same first $t'$ parities as consecutive positive integers
after a suitable translation, by matching the residue
modulo $2^{t'}$. The step-three condition on the indices
then becomes a single residue modulo three. For remaining
time $t'\ge(\log_2 D)/4$ apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with step one, modulus three and a slightly smaller
logarithmic fraction to allow for rounding. For shorter
times period $3\cdot2^{t'}$ suffices.

After $l$ fair steps with count $q_l$ the interval length
has binary log $\log_2((R-L)Y)-l+\theta q_l$. With
probability tending to one all the counts through time
$t$ differ from half the time by at most $n^{2/3}$, by
binomial tails. For $b>\gamma v$ the log lengths stay
above a positive multiple of $n$ to time $t$. For
$b>\gamma u$, $u<v$, they do so until the $h$th odd
departure, which occurs by $2h+O(n^{2/3})<t$. Abort
when a count leaves the stated band. In the recursion
the error is bounded by the fair probability of abort
times two plus the sum of the local errors weighted
by fair branch probabilities. Both tend to zero.
In the second case the grid at stopping is integral
regardless of the starting translate, since the $h$
odd steps remove the displayed denominator $3^h$ and
the sites still have odd denominator. Its real interval
depends only on the branch word. This proves the two
comparisons, including after mixing the initial classes.

For $b>\gamma v$, $F$ has fair mean one. At the
transition $u=v$ the mean of $-\sqrt n W$ tends to
zero there. To see the accuracy for this latter
conclusion, apply the comparison to the two terms
of $W$ separately. The fair means agree by binomial
convolution, and the errors before multiplication by
$\sqrt n$ are $O(n^{1-B})$ plus exponentially small in
$n^{1/3}$, with arbitrary $B$.

Suppose $\gamma u<b<\gamma v$. For a negative integer
$x$ the product bound $1\le|T^m x|\le |x|3^{J_m(x)}2^{-m}$
forces a linear positive excess $2J_m-m$. Thus its
contribution to the mean of $F$ vanishes. For positive
integers use
[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|L15526 (1)]]
at date $m$ and thresholds $k'=(m+z\sqrt n)/2+O(1)$
rounded to integers. Since
$\log_2(2^m3^{-k'}/Y)=(\gamma v-b)n+o(n)$, the
hypotheses hold. The argument of the normal distribution
there tends to $z/\sqrt{b/\gamma}$ on the cycle of one
and to minus infinity on other cycles. Indeed the
slope $\beta_C$ there is zero only on the first cycle
and strictly positive on the others. Sum using the
summable component densities. Hence the limiting
subdistribution of $(2J_m-m)/\sqrt n$ on finite
intervals is $d_1$ times a centered normal law of
variance $b/\gamma$. The test in (4) vanishes at
infinity, so the mean of $F$ tends to
$d_1/\sqrt{\rho+b/\gamma}$ by Gaussian integration.

## 3. Smoothing a real interval with the count retained

We will treat the remaining octaves by following the
path to an odd site at a prescribed count. The required
joint estimate uses a real calculation followed by
sampling. For a word $w$ of length $t$ with $l$ ones
write the composed real affine map as
$(3^l x+C_w)/2^t$. For an input probability density $H$
on the line, independent of fair bits, the output density
at count $l$ including the probability of this count is
$$
        P_{t,l}H(y)=3^{-l}\sum_w H((2^t y-C_w)/3^l).
$$
We claim that for $H$ of support radius and variation
bounded by fixed powers of $t$, uniformly,
$$
         \sup_l\|P_{t,l}H-p_t(l)f\|_1=o(t^{-1/2}).              \tag{7}
$$
Signed locations of the input are allowed.

For two such inputs $H,K$ we first prove
$\sum_l\|P_{t,l}(H-K)\|_1\ll_B t^{-B}$ for every $B$.
Discard $|l-t/2|>\eta t$ by the binomial tail for
sufficiently small fixed $\eta>0$. The Fourier transform
of the difference factors as the transform of the offset
sublaw at count $l$ times
$(\widehat H-\widehat K)(3^l2^{-t}\xi)$.
For $|\xi|\le2^{t^{1/4}}$ the second factor is
$t^{O(1)}2^{-(\gamma-\theta\eta)t}|\xi|$ in absolute
value up to a constant by equal mass. Above this
range through $U=2^{(\gamma+2\theta\eta)t}$ apply
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, proof (4)]]
to the first factor. On dyadic bands $[R,2R]$ its
squared integral is $O_D((\log_2 R)^{-D})$ whenever
$(1-\delta_D)\log_2 R\le\gamma t$ for some
$\delta_D>0$. Take $D$ sufficiently large first and
then $\eta$ small, and use symmetry for negative
frequencies. There are $O(t)$ bands.

Above $U$ the second factor is
$O(t^{O(1)}2^t3^{-l}/|\xi|)$ by variation, exponentially
small already at $U$. The first factor has squared
integral $p_t(l)$ over any period of length $2^t$ by
orthogonality: the $C_w$ are distinct at fixed count
since the lowest set bit gives the earliest one, whose
term one can subtract and repeat. Apply this bound on
the first partial period and sum the inverse squares
on successive periods. Plancherel gives any polynomial
saving in second norm. The half moments of the two
output laws are at most polynomial, since the expected
square root of the single-step multiplier is
$(1+\sqrt3)/(2\sqrt2)<1$ and the additions are
bounded. Apply Cauchy-Schwarz on a sufficiently large
polynomial interval and the half moments outside,
allowing for $t+1$ counts. This proves the comparison.

Reduce to a fixed smooth compact input $K$ by this
comparison. Split off the first bit. Each one-bit
probability image of $K$ can be replaced by $K$ for
the remaining count and output with summed first norm
error $O_B(t^{-B})$. Iterate to remaining length
$r=\lfloor t^{1/3}\rfloor$, using that binomial
convolution contracts the summed norm. The result is
$\sum_s p_{t-r}(l-s)P_{r,s}K$ up to any inverse power.
Replacing $p_{t-r}(l-s)$ by $p_t(l)$ costs $O(r/t)$
uniformly, since comparison to its binomial average
involves at most $r$ adjacent differences, each
$O(1/t)$ by the atom ratios and Gaussian bound.
Finally $\sum_s P_{r,s}K\to f$ in first norm. Indeed
$f(y)=f(2y)+f((2y-1)/3)/3$ follows by separating
the first gap in the stationary equation of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
Hence $f$ is stationary under the fair raw step.
Approximate it in first norm by a fixed smooth compact
density and use the comparison and contraction. Multiplying
by $p_t(l)=O(t^{-1/2})$ proves (7).

## 4. Observing an odd site on a ternary grid

For odd positive $R$ write $\Pi_R(y)=2f(y/R)/R$ on
positive odd $y$. These are probabilities by L13786 (2).
From a positive odd numerator $y$ at denominator $3R$
the next odd numerator at denominator $R$ is
$(y+R)/2^{g}$ with $g=v_2(y+R)$. Thus $\Pi_{3R}$ pushes
exactly to $\Pi_R$ by the stationary equation, as in
L13786, proof Section 6. No reduction to lowest terms
is needed.

Suppose a starting denominator is $3^d$ and we observe
the odd site with $e$ earlier odd departures, where
$d\asymp n$, $e\asymp n$ and $e\le d/4$. Denote its date
by $t$, its numerator at $R=3^{d-e}$ by $y$, and mark
failure by a separate symbol. The following joint laws
have summed absolute errors $o(1)$:
$$
 \begin{array}{ll}
 \text{all numerators on an interval:}&
              \tfrac12 p_t(e)\,\Pi_R(y),\\
 \text{odd numerators of law }\Pi_{3^d}:&
              \tfrac12 p_{t-1}(e-1)\,\Pi_R(y).
 \end{array}                                                  \tag{8}
$$
The first input is uniform on the grid in a real interval
of width between $1/2$ and one and location at most
polynomial in $n$ on either side of zero. The displayed
laws give no mass to failure. Their time laws are,
respectively, a sum of $e+1$ fair geometric gaps minus
one and a sum of $e$ such gaps.

For the first assertion take $H$ uniform on that interval.
The exact sampled sublaw of $(t,y)$ on odd $y$, allowing
either sign, is
$$
                R^{-1}P_{t,e}H(y/R)
$$
up to a common normalizing factor $1+O(3^{-d})$.
Indeed each word with $e$ ones at time $t$ gives just
one input numerator $2^t y-R C_w$. Inverting even and
odd steps shows that this gives the correct parities.
The odd endpoint makes this date unique, even if the
initial numerator is even. For the second assertion
replace $f$ at the input by a fixed smooth probability
density $H$ compactly supported on the positive line.
The corresponding exact mass from weights $2H/3^d$
sampled at the initial odd sites is
$$
                 R^{-1} P_{t-1,e-1} H_1(y/R),
$$
where $H_1(u)=(2/3)H((2u-1)/3)$ is the probability
image under an odd step. The first letter is forced,
and its factor $2/3$ accounts for sampling only odd
starts. The replacement costs at most $\|f-H\|_1+o(1)$
for the whole law by Riemann sums. Indeed $f$ is
Riemann integrable on compact intervals by L13786,
proof Section 4, which allows discontinuities only at
dyadic points, and its tail is $O((1+x)^{-2})$.

For $|t-2e|\le C\sqrt e$ the sampled real densities
can be compared by (7) at cost $o(e^{-1/2})$ per
date in the integral. For the smooth or interval inputs
the error of replacing them by cell values at the odd
grid is bounded in first norm by the mesh $2/R$ times
the variation, hence $O(2^t3^{-d}\operatorname{var}H)$
by the word formula. This is exponentially small.
For $f$ the cell error is $o(1)$ by the same Riemann
argument, multiplied by the binomial probabilities.
This proves (8) over the central dates after summing,
letting the approximation error in $H$ tend to zero.
Both model time laws have mean $2e+O(1)$ and variance
$2e+O(1)$. Increase $C$ and use total mass one to
control every omitted date and failure. The construction
allows fixed positive lower bounds on $e/n,d/n$ with
uniform errors.

We also need a bound on the raw signs during the final
$d$ returns from $\Pi_{3^d}$. Let $H_d$ be their duration
and $Y$ the sampled starting fraction. Then
$$
 \mathbb E\max_{0\le l\le H_d}|2J_l(Y)-l|=O(\sqrt d),\qquad
               \mathbb E|H_d-2d|=O(\sqrt d).                  \tag{9}
$$
At depth $d$ the mass of each numerator class modulo
$2^d$ is $O(2^{-d})$ by summing the quadratic bound
for $f$ on that progression. The lifting bijection
therefore bounds probabilities of any event in the first
$d$ bits by a constant times fair probabilities. Through
$d$ raw steps the maximum has expectation $O(\sqrt d)$
by the second moment maximal inequality. The first
$\lfloor d/4\rfloor$ returns finish by then except with
exponentially small probability by the binomial tail.
For an overrun use Cauchy-Schwarz. Each return gap has
bounded second moment uniformly. From $\Pi_{3R}$ a gap
at least $l$ requires $y+R=0\bmod2^l$. For $2^l\le2R$
the progression bound gives $O(2^{-l})$, and otherwise
sum $O(R/(a2^l)^2)$ over $a\ge1$. Stationarity at each
new depth now bounds the second norm of the whole block
duration by $O(d)$. Thus the expected maximum through the
block is $O(\sqrt d)$. Restart from the exact stationary
marginal and sum these estimates over geometrically
decreasing depths, treating bounded depths by the gap
bound. This gives the first estimate in (9). The second
follows at $l=H_d$, where $J_l=d$.

## 5. The clock up to the integer grid

In a signed octave subinterval as in Section 1 let
$0<b<\gamma\min(u,v)$. Write $\tau_l$ for the date of
the odd site with $l$ earlier odd departures and $Z_l$
for its numerator with denominator $3^{h-l}$, for $l\le h$.
Again keep a separate symbol for failure. If $2l/n\to w$
with $b/\gamma<w\le u$, and $h-l$ is bounded below by a
positive multiple of $n$, then in summed absolute error
$o(1)$,
$$
 \Pr(\tau_l=t,Z_l=z)\ \simeq\ g_l(t)\Pi_{3^{h-l}}(z),
 \qquad
 g_l(t)=\frac{\exp(-(t-2l)^2/(4l))}{\sqrt{4\pi l}}.          \tag{10}
$$
This includes negligible probability of failure. We use
the sampled Gaussians on the entire integer line. Their
masses tend to one by Riemann sums.

First run a fair word until time $t$ when the length
$(R-L)Y3^q2^{-t}$ of the image interval first falls to
at most one, with $q$ the count so far. Its length is at
least $1/2$. With probability tending to one,
$$
 t=t_0+O(n^{2/3}),\qquad q=t/2+O(n^{2/3}),\qquad
 t_0=\gamma^{-1}\log_2((R-L)Y).
$$
Indeed the count stays within $n^{2/3}$ of half the time
up to $Cn$ with probability tending to one for any large
fixed $C$, as used in Section 2. The image interval
then also has polynomial location with probability
tending to one. Its initial location contributes a
bounded term at stopping and the affine offset has
expectation $s/4$ at every deterministic time $s$,
since the mean multiplier is one. Use a union bound up
to $Cn$, for instance at threshold $n^4$.

On each of these good prefixes $w_0$ we have $q<l\le h$. Every
numerator $y$ at depth $h-q$ in the image interval gives
exactly one original numerator $2^t y-3^{h-q}C_{w_0}$ with
that prefix, by the same inversion as in Section 4.
The number of such $y$ differs by at most one from
$(R-L)Y3^h2^{-t}$, exponentially large since $h-q$
is of order $n$. The true prefix mass is therefore
$2^{-t}$ times one plus an exponentially small relative
error. Distinct stopped words give disjoint inputs,
so the remaining true mass is negligible too. Conditional
on a prefix the grid in the image interval is uniform.

Now $l-q$ and $h-l$ are both at least fixed positive
multiples of $n$. Split $l-q$ into a fixed number of
as nearly equal positive blocks as possible, large
enough in number that each size is at most $(h-l)/4$.
Apply (8) first from the uniform interval, then from
the odd law at each new depth. Each replacement costs
$o(1)$ in summed absolute error even after continuing
the evolution, by contraction. This leaves an endpoint
of law $\Pi_{3^{h-l}}$ independent of the time, which
is $t-1$ plus a sum of $l-q+1$ independent geometric
gaps.

After centering the time at $2l$ and scaling by
$\sqrt n$, its conditional law on this mesh differs in
summed absolute mass by $o(1)$ from the sampled normal
with mean $(t-2q+1)/\sqrt n$ and variance $2(l-q+1)/n$.
Indeed for $N$ gaps the mass at $s$ is
$p_{s-1}(N-1)/2$. Stirling on $|s-2N|\le C\sqrt N$
gives $g_N(s)+o(N^{-1/2})$ uniformly, and the variance
$2N$ controls the remainder as $C$ increases.

The conditional variance tends to $w-b/\gamma>0$.
For the mixture of means, $(t-2q)/\sqrt n$ tends in
law to a centered normal of variance $b/\gamma$.
To see this use the fair word at $\lfloor t_0\rfloor$.
The maximum displacement of the centered walk on the
$O(n^{2/3})$ window around that time is $o(\sqrt n)$
in probability by the second moment maximal inequality
in each direction. Thus mixing the conditional normal
densities gives the centered normal of variance $w$ in
the limit. This convergence is uniform on bounded
intervals by the common derivative bound, and the
mixtures have tight tails by tightness of the means
and bounded variance within each component. The same
holds on the mesh by the uniform variation bound for
these normals. Rescaling back proves (10).

Equation (10) also holds for $l=h$. To prove it take
$D=\lfloor\zeta n\rfloor$ with $\zeta>0$ small and fixed,
so $2(h-D)/n$ has limit greater than $b/\gamma$.
Use (10) at $h-D$. Starting from the resulting independent
odd site at depth $D$, the remaining duration is $H_D$
of (9), and the final numerator has marginal $\Pi_1$.
We need no independence between these last two variables.
Replacing $H_D$ by $2D$ when shifting the time law
$g_{h-D}$ costs $O(\sqrt{D/n})$ in summed absolute mass,
even keeping the final numerator. Indeed every unit of
shift costs at most the variation $O(n^{-1/2})$ of the
earlier Gaussian, and (9) bounds the expected shift.
Changing the variance from $2(h-D)$ to $2h$ then costs
$O(\zeta)+o(1)$ by scaling and Riemann sums, since the
normal density has bounded first norm derivative with
respect to variance near variance one. Let $\zeta$
decrease to zero. This proves the assertion at $h$.

## 6. The two level limits

For $u<v$ in the interior octaves, $m-\tau_h$ is
positive of order $n$ with probability tending to one
and $J_m=h+J_{m-\tau_h}(Z_h)$. For fixed positive odd
$z$ visiting one, $2J_r(z)-r$ is bounded, by eventual
alternation. For any other such $z$ this excess tends
to infinity at least linearly, because every odd input
is at least three and
$$
             1\le T^r z\le z(10/3)^{J_r(z)}2^{-r}.
$$
Apply (10) at $h$. The first case gives a centered
normal limit of variance $u$ for $(2J_m-m)/\sqrt n$
since $(2h-\tau_h)/\sqrt n$ has that limit. In the
second case the test in (4) tends to zero. Truncating
the probability $\Pi_1$ to finitely many sites and
then removing the truncation gives mean
$\pi_1/\sqrt{\rho+u}$ for the limit of $F$ on each
sign.

If $u>v$, take $l=\lfloor(m+s\sqrt n)/2\rfloor$
for fixed real $s$. Then $h-l$ is of order $n$.
The event $J_m\le l$ means $\tau_l\ge m$ with an absent
site counted at infinity. By (10) its probability tends
to the centered normal distribution function of variance
$v$ at $s$. This gives mean one for the limit of $F$,
as $\rho+v=1$.

Integrate as in Section 1. For $u>v$ the result is
$2\ln2$. For $u<v$ the outer octaves of Section 2,
the intermediate positive octaves and the interior
octaves of both signs give respectively
$$
 \begin{aligned}
 2(1-\gamma v)\ln2&=\ln3+\lambda\rho,\\
 \gamma d_1\ln2\int_u^v\frac{dx}{\sqrt{\rho+x}}
        &=\lambda d_1(1-\sqrt{\rho+u}),\\
 2\gamma u\ln2\frac{\pi_1}{\sqrt{\rho+u}}
        &=\lambda u\pi_1/\sqrt{\rho+u}.
 \end{aligned}
$$
This proves (1).

## 7. The last sign at the transition

Let $A_n=(2h-j)/\sqrt n\to A\ge0$, so $u=v$.
In each interior octave $0<b<\gamma v$ consider the
mean of $-\sqrt n W$. By (4) we may use the test
$\sigma(T^j x)B_\rho((2J_j(x)-j)/\sqrt n)$.

First restrict to $j<\tau_h$. Again use (10) at
$h-D$ with $D=\lfloor\zeta n\rfloor$ for fixed small
$\zeta>0$. Its date exceeds $j$ with negligible
probability. Denote the independent odd fraction at
depth $D$ by $Y_0$. Conditional on $Y_0$, the remaining
sum over possible earlier dates is
$$
 \sum_{0\le l<H_D}
 \sigma(T^l Y_0)\ g_{h-D}(j-l)
 B_\rho\left(\frac{2(h-D)+2J_l(Y_0)-j}{\sqrt n}\right).
$$
The weight multiplying the sign has maximum and total
variation $O(n^{-1/2})$. This follows from the Gaussian
bound and variation, since $B_\rho$ has bounded variation
and its argument is nondecreasing in $l$. The partial
sums of the signs are $2J_l(Y_0)-l$. Summation by parts
and (9) therefore give $O(\sqrt\zeta)$ for the absolute
value of the mean, aside from $o(1)$ for fixed $\zeta$.
Let $\zeta$ decrease to zero. This proves cancellation
before the integer grid.

On $j\ge\tau_h$, (10) at $h$ gives the mean up to $o(1)$
as
$$
 M_n=\sum_{z>0\ {\rm odd}}2f(z)\sum_{r\ge0}
    \sigma(T^rz)\,g_h(j-r)\,
        B_\rho\left(A_n+\frac{2J_r(z)}{\sqrt n}\right).         \tag{11}
$$
This expression is bounded and independent of the
octave. As in Section 1 the error tends to zero uniformly
on compact ranges of $b$ by subsequences. Section 2
gives zero in the limit on the outer octaves. Integrating
yields $Z_n=\lambda v M_n+o(1)$.

## 8. Uniform bounds with no frequency assumption

Pass from an arbitrary subsequence to one on which, for
every positive odd $z$, the linear interpolation of
$$
                  d_n(r/\sqrt n)=(2J_r(z)-r)/\sqrt n
$$
converges locally uniformly to a function $d$ depending
on $z$. This is possible by the common Lipschitz bound
one, the value zero at zero and a diagonal choice.
The slopes on successive mesh intervals are the signs
in (11). Against any continuous compactly supported
test they converge weakly to $d'$ by integration by
parts for smooth tests and uniform approximation.
The remaining factors of (11) after extracting the
mesh width converge locally uniformly. The tails are
bounded uniformly in $z$ by Gaussian tails times a
constant. Thus the inner sum tends to
$$
  \int_0^\infty d'(t)\frac{e^{-(A+t)^2/(2v)}}{\sqrt{2\pi v}}
                         B_\rho(A+t+d(t))\,dt.
$$
Put $S=\sqrt{\rho v}$, $a=A/S$, $x=a+t/S$ and
$y(x)=d(S(x-a))/S$. The integral is
$\sqrt{v/(2\pi\rho)}\,K(y)$ with
$$
 \begin{aligned}
 E(x,y)&=\exp(-x^2/2-vxy-vy^2/2),\\
 K(y)&=\int_a^\infty y'(x)(x+y(x))E(x,y(x))\,dx.
 \end{aligned}
$$

For a visitor to one $y=0$. For any other eventual cycle
the period gives $y(x)=\beta(x-a)$ with
$\beta\ge2/\log_2(10/3)-1>1/11$ by Section 6 and
$(10/3)^6<2^{11}$. An orbit which never repeats
eventually exceeds every fixed $N$. Its positive
product bound from then on uses $3+1/N$ in place of
$10/3$. Thus $\liminf J_r(z)/r\ge1/\theta$ by letting
$N$ increase. Since $3^5<2^8$, this implies
$y(x)\ge(x-a)/4$ for all $x\ge a$. In all cases
$0\le y(x)\le x-a$ and $|y'|\le1$ almost everywhere,
giving $|K(y)|\le2e^{-a^2/2}$ as $a\ge0$.

For the linear function $y_\beta=\beta(x-a)$ with
$0<\beta\le1$,
$$
 K(y_\beta)\ge\frac{\beta}{1+\beta}e^{-a^2/2}.
$$
Indeed the negative logarithmic derivative of
$E(x,y_\beta)$ is $x+v y_\beta+v\beta(x+y_\beta)$,
at most $(1+\beta)(x+y_\beta)$. Integrate the resulting
inequality. This suffices for nontrivial cycles.

For a path with no repeat use $\beta=1/4$. Integrate
the derivative of $E(x,y(x))$ to write
$$
 vK(y)=e^{-a^2/2}-\int_a^\infty(x+v y)E(x,y)\,dx.
$$
The partial derivative of the integrand with respect
to $y$ is $v(1-(x+v y)(x+y))E(x,y)$, bounded above
by $v(1-x^2)_+ e^{-x^2/2}$ for $x,y\ge0$. Since
$0\le y-y_\beta\le(1-\beta)(x-a)$,
$$
 \begin{aligned}
 K(y)&\ge K(y_\beta)-(1-\beta)
              \int_a^\infty(x-a)(1-x^2)_+ e^{-x^2/2}\,dx\\
 &\ge e^{-a^2/2}
       \left(\tfrac15-\tfrac34(2e^{-1/2}-1)\right)
       > e^{-a^2/2}/25 .
 \end{aligned}
$$
For the second line put $s=x-a$. The integral is at
most $e^{-a^2/2}\int_0^1s(1-s^2)e^{-s^2/2}\,ds$,
with the latter integral equal to $2e^{-1/2}-1$ by
substitution. The first five terms of the exponential
series give $e^{1/2}>211/128>150/91$ for the strict
inequality.

Average with the summable weights $2f(z)$ in (11)
and multiply by $\lambda v$. This proves (2) on every
such subsequence and hence in general. The difference
of the two limits in (1) at $u=v$ follows by substitution.
Since $f(z)>0$ at every positive odd integer by L13786,
$\pi_1=1$ holds exactly when every such integer visits
one. Every positive integer reaches its odd part.
This proves both equivalences.
