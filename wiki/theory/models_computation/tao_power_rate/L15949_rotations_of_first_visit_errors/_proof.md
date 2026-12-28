---
name: theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/_proof
desc: |
  Pass from inverse paths to moving targets. Compare a
  smoothed law to one octave of actual clocks and remove
  those clocks before taking a normal limit.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/_proof

***

Use the notation and standing of
[[theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/_index|L15949]].
Write $s+\nu$ for translation of a measure by $s$.

## 1. Separation at moving targets

By L15452 with constant test one, uniformly on arcs $I$
and over targets,
$$
 m_h(U_y\cap I)=c\rho_y(I)+o(1),\qquad c=2\gamma^{3/2}/\sqrt\pi .
$$
This gives weak comparison along arbitrary sequences, even
after translating, by approximating continuous tests with
step functions. For $3\mid y$ the visitors are just $2^k y$
for $k\ge0$ and there is only one phase. Otherwise L14158
gives $d_y>0$ and an atomless mark law.

Consider targets with $d_y\ge\epsilon>0$. We can pass to a
constant subsequence or one going forward on a single
escaping trajectory. Indeed the components have natural
densities summing to one by the tilted minimum distribution
of L14130, since a start and its minimum have the same
component. Only finitely many components can occur. Fix
one and choose a forward path in it, the cycle itself in
the periodic case. Off-path targets with distinct first
joins to this path have disjoint visitor sets. A common
visitor would visit both before joining, giving the same
join. Thus we need consider only finitely many joins.

Infinitely many distinct such targets at one join $w$
would have unbounded first-visit depths $k$ to $w$ by
finite branching. All are prime to three and this property
persists forward to $w$. By L14174(2), for large $k$ the
inverse path from $w$ has site $y$ at depth $k$ with
probability $d_y/d_w$. This specifies a whole prefix by
forward iteration. The maximum prefix probability tends
to zero. Otherwise finite branching gives an infinite
path all of whose prefixes have probability bounded below,
hence an atom. That contradicts the atomless law of its
limiting mark. This proves the subsequence assertion.

On an escaping path in component $A$ write $e(v)$ for
the infinite error from $v$. It tends to zero along the
path by summability in L15107. By concatenation,
$e(v)+\rho_v$ increases along the path to the infinite
error law $\tau_A$ in total variation. Indeed the measures
are nested by the corresponding empirical inclusions.
For fixed $R$, once all members of $A$ through $R$ have
joined, the omitted starts have tilted minimum site
greater than $R$. The tail tends to zero by L14130.
Thus the untranslated laws converge weakly to $\tau_A$.

The opening assertion of the L14174 proof gives mutual
singularity of the mark laws for disjoint visitors under
every positive dilation. It also gives singularity for
one law against any of its nonidentity dilates. Restrict
to countably many sheets of the logarithm modulo $\Delta$.
A rotation $s$ compares sheets by factors
$2^{-s-m\Delta}$, $m\in\mathbb Z$, all different from
one if $s\ne0$ on the circle. Hence we have the same
singularities under rotation. This extends to different
components with either law replaced by the exhaustion
limit above, since each limit is absolutely continuous
with respect to a positive summable mixture of its
approximants. For a single ray and its own nonzero
rotation, any two approximants before rotation are
dominated by a common later approximant, so the same
argument works.

If (1) fails, take intersections with scaled mass bounded
below. Both visitor masses stay bounded below. Extract
the stated subsequences and a limiting rotation. In the
disjoint case, when at least one sequence advances down a
ray, the two components must differ. Otherwise a fixed
target eventually visits the advancing one, or the two
rays eventually merge. In the self comparison the limiting
rotation is nonzero. Thus in every case the two limiting
laws after the relative rotation are mutually singular.
But a subsequential weak limit of $m_h$ on the intersection
is nonzero and dominated by $c$ times each law, by the
arc comparison tested on nonnegative continuous functions.
This proves (1).

## 2. The cost of a lap

For $y$ visiting $z$ let $\alpha=E_z(y)$. Appending this
suffix adds $\alpha$ to every first-visit phase at $y$
unless $z$ occurred strictly earlier. In that case the two
targets lie on one cycle and the appended visit occurs
one lap after the first visit to $z$. Subtract the lap
error $b$ to obtain the correct rotation $\alpha-b$.
Taking the two closures and their neighborhoods gives the
cover. For the cycle through one the lap contributes zero
modulo $\Delta$, proving the negative direction of (2).

An extra cycle has at least two odd departures, since a
single one would give $(2^k-3)y=1$ for its odd site and
period $k$. Its lap error before reduction is $k-\theta j$
for $j$ odd departures. It lies strictly between zero
and $j\Delta$ by summing $\log(1+1/(3x))$ at odd sites
$x>1$. Irrationality of $\theta$ excludes a multiple of
$\Delta$ strictly in this range.

Choose two different odd departures $y\to z$ and
$y'\to z'$. The even predecessors $w=2z,w'=2z'$ are
off the cycle and prime to three. Their visitors first
enter at $z,z'$ respectively. Thus translating $F_w,F_{w'}$
by the respective suffix errors to $y$ gives subsets
$B,B'$ of $F_y$ satisfying
$$
 B+\alpha-b\subset F_z,\qquad B'+\alpha\subset F_z .
$$
The first branch reaches $z$ before $y$ and the second
reaches $y$ first. Each rotation is at distance at least
$\operatorname{dist}(b,0)/2$ from one of the two
alignments. By (1) for $z$ against itself the corresponding
rotated branch tube intersects $U_z$ in scaled length
$o(1)$ uniformly. This leaves at least
$c\min(d_w,d_{w'})-o(1)$ uncovered, giving (2).

## 3. Coverage by closed sets

For fixed $y$ missing one we claim $\rho_y(s+F_1)=0$ for
every $s$. Singularity alone concerns measures. If the
claim fails, singularity and inner regularity give a compact
$B\subset s+F_1$ of positive $\rho_y$ mass but null for
$s+\rho_1$. Then $m_h(B_h)\to0$, since any weak limit on
these neighborhoods is supported on $B$ and dominated by
$c(s+\rho_1)$.

Partition the circle into intervals of lengths in $[h/2,h]$.
For each cell $I$ put
$r_h=\rho_y(I)/(|I|\sqrt{\log(1/h)})$ on it. The cell
version of L15452 gives bounded $\int r_h^{1/50}\,d\rho_y$
since $1/50<\eta/(1-\eta)$ there. Cells meeting $B$ are
inside $B_h$, so splitting at $r_h=R$ gives
$$
 \rho_y(B)\le Rm_h(B_h)+O(R^{-1/50}).
$$
Let $h$ decrease to zero and then $R$ increase to infinity.
This contradiction proves the claim. Exhaustion extends
it to $\tau_A$ for each escaping component.

Covered mass attains a maximum by upper semicontinuity for
a closed tube. On success the cover to one is exact by §2.
If covered mass stays positive along missed targets, extract
subsequences as in §1. The rotated tubes eventually lie in
every fixed closed positive neighborhood of the limiting
translate of $F_1$. Weak convergence followed by decreasing
the neighborhood radius contradicts the claim. This gives
(3). Cycle sites have the full component mass and escaping
rays exhaust theirs. Since the masses sum to one this also
gives the assertion about the supremum.

For the finite comparison L14131 gives negligible omitted
visitor mass at either deadline since $1/\gamma<5$. The
first-list empirical measures therefore tend weakly to
$\rho_y$, of positive mass. On a miss use the same closed
neighborhood argument for a convergent subsequence of
chosen rotations. On success the same start witnesses
the match, since the suffix has fixed length, with the
ordinary lap harmless when $y=2$.

For example, tolerance $\log(1+\delta)$ for rational
$\delta\ge0$ allows an exact rational test. Put $r=4/3$.
Seek $\lambda\in[1,r]$ common to all matches, requiring
$$
 (1+\delta)^{-1}\le
 \lambda r^m D_y(x)/D_1(x')\le1+\delta
$$
for some second entry $x'$ and integer $m$ per covered
entry. Only finitely many $m$ contribute. Count the
unions of closed intervals per first entry at all their
endpoints. A maximum occurs there unless all are empty.

## 4. An interval of starts in place of smoothing

We prove (4) first for fixed $y$ prime to three. Write
$f=\mathbf1_{P(y)}$, $M=t-2j$ on a hit and $M=0$ on a
miss. A fixed integer may be added to the clock on hits.
With the original clock, reflect the phase to
$$
 \log y-E_y(x)=\log x-M(x)\pmod\Delta .
$$
This just reflects the profile and bump and changes the
uniform origin. Denote the resulting limiting measure by
$\nu$ and its smoothed density by $a$. A fixed clock
addition translates $\nu$. Choose $H$ a multiple of
$\Delta$ in $[n+n^{4/5},n+n^{4/5}+\Delta)$ and set
$x(s)=\lfloor2^s\rfloor$. On $[H,H+\Delta)$ push
$f(x(s))\,ds/\Delta$ forward by $s\mapsto s-M(x(s))$.
This is piecewise translation on occupied intervals.
Call the density relative to probability length $b$. Then
$$
                       \|a-b\|_1=o(1).                           \tag{6}
$$

First smooth both laws. Test with an arbitrary function
bounded by one, moving the convolution onto the test to
obtain $g$ with Lipschitz constant $O(2^n)$. Put
$F(s)=f(x(s))g(s-M(x(s)))$. On every subinterval of
$[v,v+1]$, $v\ge H$, the integral of
$$
              F(s)-\tfrac12F(s-1)-\tfrac12F(s+1-\Delta)
$$
is $O_A((v-n)^{-A})$ for any fixed $A>0$.

Indeed use pieces of length $2^{-(v+n)/2}$ and discard
at most two short ends. Freeze $s$ inside the test before
subtracting the clock, at cost $O(2^{-(v-n)/2})$ per
unit mass. In the real start coordinate $2^s$ the density
on each piece is constant up to relative error
$O(2^{-(v+n)/2})$. Rounding the endpoints costs the
reciprocal of the interval length, $O(2^{-(v-n)/2})$.
Even floors give the full halved interval and add one to
the remaining clock. Odd floors give the class two modulo
three in the interval scaled by $3/2$, up to bounded
endpoint changes, and subtract one. Here $s+1-\Delta$
represents $s+1$. Replace that class by the full interval
by L13897 with step one, modulus three and
$\lfloor(v-n)/8\rfloor$ further dates. This duration is
at least a fixed fraction of the binary log length.
The fixed target cannot be reached during the block,
since each step at worst halves the start. Hence endpoint
and count determine the remaining visitor test and clock.
This proves the residual estimate.

Integrate from $D=H+\Delta$ to infinity, first taking
the upper endpoint to infinity at fixed $g,n$. On late
intervals of fixed length we may replace $s$ by
$\log x(s)$ at vanishing cost. Partial summation of the
empirical limit gives mean $\int g\,d\nu$. The upper
boundary coefficient is $(1-(1-\Delta))/2=\gamma$.
Summing the residual with $A>2$ gives uniformly
$$
 \gamma\int g\,d\nu=
 \tfrac12\int_{D-1}^D F(s)\,ds-
 \tfrac12\int_D^{D+1-\Delta} F(s)\,ds+o(1).
$$
In the second integral replace $F(s)$ by $F(s-1)$.
The floor at $s$ is twice the earlier floor or one more.
L14135 compares the adjacent starts at $\lfloor H/4\rfloor$
steps with error $o(1)$ in length by covering with whole
binary periods. They agree in site and count before
either can hit. Exact halving for the even start now gives
the same label and a clock increment of one. Cancellation
leaves the integral over $[H,D]$ divided by $\Delta$,
proving comparison with the smoothed row.

To remove the row smoothing, sample $s$ on this row and
$w$ from the scaled bump independently. The seam costs
$O(2^{-n})$. The pair of floors at $s,s+w$ has mass at
most $O(2^{-H}2^{n-H})$ per pair, and there are
$O(2^{H-n})$ possible differences. At each difference
L14135 for $\lfloor H/4\rfloor$ steps bounds failures
among the first floors by
$O(2^H(1+\sqrt{H-n})/\sqrt H)$, using whole periods.
Total failure probability is $o(1)$. On agreement the
clock and label are unchanged, so shifting the coordinate
by $w$ gives exactly the output at the shifted input.
That input is uniform after wrapping. This proves (6).

Let $s_i$ represent $u+i$ in the row and write
$x_i=x(s_i)$. In the sum for $Z_{n,L}$ substitution of
$b$ costs $O_\psi(\sqrt L)\|a-b\|_1$ in first mean.
With the reflected profile still denoted by $\psi$ the
result unfolds exactly, almost everywhere, to
$$
 \frac1{\sqrt{Ln}}\sum_{i\in\mathbb Z}
 f(x_i)\psi\left(\frac{i-M(x_i)}{L\sqrt n}\right).
$$
Indeed the summand at $u+j$ receives the translate with
clock $m$ from $i=j+m$. Only finitely many clock values
occur on a fixed row.

Dropping $M$ costs at most
$$
 \frac{C_\psi}{\sqrt L}
 \mathbb E_s\left[f(x(s))\min\left(\frac{|M(x(s))|}{\sqrt n},L\right)\right]
                                                                    \tag{7}
$$
in first mean. Every $s_i$ has the same marginal and
the sum of absolute differences of the sampled profiles
shifted by integer $m$ is $O_\psi(\min(|m|,L\sqrt n))$
by variation and support. On a hit $t-\theta j=H+O_y(1)$
by the positive lower bound for $D_y$ in L14174 proof (1).
Thus $M=(2/\theta)(H-\gamma t)+O_y(1)$ allowing also
the fixed clock shift. By L14131 and partial summation on
the fixed-ratio interval, the sublaw of $M/\sqrt n$ on
hits tends weakly to $d_y$ times a centered Gaussian of
variance $1/\gamma$. For fixed $L$ the expectation uses
a bounded continuous truncation. Its limit is bounded by
an absolute constant independent of the fixed target
and shift. This proves a limiting cost $O_\psi(L^{-1/2})$.

For an escaping component use the reflected chart
$\log v_0+e(v_0)-E_\infty$ from any fixed unit $v_0$
on the ray. The image of any odd step is a unit modulo three. For a later $v$ this chart on $P(v)$ differs from
$\log v-E_v$ by a fixed integer modulo $\Delta$, by
the same clock identity on the segment from $v_0$ to $v$.
Apply the comparison at fixed $v$. Replacing the measure
and the clock-free label by their full component versions
costs in limiting first mean at most
$O_\psi(\sqrt L)(p-d_v)$ by positivity, the row marginal
and partial summation. Let $v$ advance at fixed $L$.
By §1 this gives the same comparison with
$f=\mathbf1_A$. The case $3\mid y$ has zero limiting
measure and is immediate.

## 5. The spatial law after removing the clock

For any fixed list $j_i/\sqrt n\to z_i$ with integer
$j_i$, the labels $f(x_{j_i})$ tend jointly to the colors
of standard coalescing Brownian motions starting at
$z_i$ and run for time $1/\gamma$, with independent
Bernoulli $p$ colors per final cluster.

To prove it, split $0\le u<\Delta$ at all the wraps,
a bounded number. On each piece
$s_{j_i}=H+u+j_i-h_i\Delta$ with constant integers $h_i$.
Put $b_i=j_i-2h_i$, $b_*=\min_i b_i$,
$\ell_i=b_i-b_*$, $r_i=\lfloor\ell_i/2\rfloor$.
These parameters are $O(\sqrt n)$, and
$$
 2^{s_{j_i}}=2^{\ell_i} V_i,\qquad
 V_i=2^{H+b_*+u}3^{h_i}.
$$
We can replace $\lfloor2^{\ell_i} V_i\rfloor$ by
$\lfloor3^{r_i} V_i\rfloor$ at cost $o(1)$ in label
probability. Here and below errors on a piece use
unconditional mass. The density of $V_i$ is bounded by
a constant times uniform density on an interval of size
$2^{n+o(n)}$ with comparable lower endpoint.

Indeed for this uniform comparison write $V_i=q+w$
with $q$ integral and $0\le w<1$. The first $\ell_i$
parities of the first floor depend only on $w$ and are
fair independent bits for uniform $w$, by successive
halving with odd multiplier. Boundary unit cells cost
$o(1)$. After those steps its site and the proposed
second floor are affine in $q$ with slopes $3^J$ and
$3^{r_i}$, where $J$ counts the odd steps. Their
intercepts are $O(3^{\ell_i+1})$ by iteration from
the remainder. Express the larger-slope argument as
$3^{|J-r_i|}$ times the other plus an integer of log
size $O(1+\ell_i)$. The smaller slope is odd. Its
residues over $q$ are uniform modulo $2^m$ up to
negligible boundary error for $m=\lfloor n/4\rfloor$.
L14135 applies on those residues because lifting by
$2^m$ adds $3^{J_m}$ to a site, preserving the event of
equal sites and adjusted counts. The failure bound after
averaging over $w$ is
$$
 O\left((1+\mathbb E|J-r_i|+\sqrt{\ell_i})/\sqrt n\right)
 +o(1)=o(1)
$$
by the binomial variance. No fixed target is accessible
before these comparisons finish. A meeting suffices for
the component label as well.

Put $d=\min_i(h_i+r_i)$, $e_i=h_i+r_i-d$ and
$X=2^{H+b_*}3^d$, so $\log X=n+o(n)$. With
$Y=\lfloor X2^u\rfloor$ the new arguments differ from
$3^{e_i}Y$ by integers in $[0,3^{e_i})$ determined by
the fractional part of $X2^u$. Conditioning as above,
L14135 with odd slope for the base and additive shift
of log size $O(1+\sqrt n)$ removes them at cost $o(1)$.

Now apply
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/affine_labels|L15444, affine comparison (1)]]
with one primitive form $Y$, all multipliers $3^{e_i}$
and zero intercepts. Use the first hit of $\{y\}$ or
the component label as appropriate. The powers are
$X^{o(1)}$. Fixed subintervals of $Y/X$ suffice by
approximating the log density on $[1,2^\Delta]$ by
steps and rounding the finitely many wrap cuts to that
grid with arbitrarily small error. The starting positions
are $2\sqrt{\gamma/\log X}\,e_i$. Since
$2(h_i+r_i)=j_i-b_*+O(1)$, these converge up to common
translation to $\sqrt\gamma z_i$. Nearby positions couple
by the Brownian meeting bound. Scaling time one gives
the asserted law.

## 6. Quantitative normal comparison

At fixed $L$ the clock-free sums have all moments
converging to the spatial integrals of the finite color
moments in §5 with weight $\psi(z/L)/\sqrt L$ per
coordinate. Indeed use step functions on mesh $1/\sqrt n$
and dominated convergence. The same limits arise by
coloring a finite mesh directly by the Brownian law and
letting its spacing decrease to zero. A pair at distance
$|z|$ meets by the terminal time with probability
$$
 P(z)=\operatorname{erfc}(\sqrt\gamma |z|/2)
$$
by reflection of the difference at variance rate two.
Thus moving a point by $h$ changes its color with
probability $O(|h|)$ in a common system. This gives
continuity of the moments, using consistency of sublists
as in L15444. All sums are bounded at fixed $L$.
Polynomial approximation gives a common limiting law
and convergence in $W_1$ by finite uniform nets for
one-Lipschitz tests vanishing at zero.

Center each color by $p$. This removes a deterministic
term tending to zero because $\int\psi=0$. On a finite
Brownian mesh add the weights (including mesh lengths)
in each final cluster to obtain $w_i$. The centered sum
$S$ conditional on the partition has independent terms
bounded by $|w_i|$ and variance $Q=V\sum_i w_i^2$ for
$V=p(1-p)$. In the mesh limit we have
$$
 \mathbb E Q=c_0V+O_\psi(1/L),\qquad
 \operatorname{Var} Q=O_\psi(1/L),\qquad
 \mathbb E\sum_i|w_i|^3=O_\psi(L^{-1/2}).                       \tag{8}
$$
The bounds suffice as upper limits. The mean equals in
the limit
$$
 V\int_{\mathbb R}P(z)\int_{\mathbb R}
               \psi(t)\psi(t+z/L)\,dt\,dz .
$$
The inner integral is $1+O_\psi(|z|/L)$ and
$\int P=c_0$ by integrating the Gaussian tail. For the
third powers use absolute coefficients. Three sites in
one cluster require the extremes to meet, giving Gaussian
decay in their diameter. For the variance expand the
covariance of two pair meeting indicators on four sites.
Split at a largest gap. If one pair crosses the gap,
bound by twice its meeting probability. Otherwise run
the sides independently until a cross meeting, coupling
to the unsplit system up to that time. A cross meeting
requires a displacement of at least half the gap by
some motion. Reflection gives Gaussian decay again.
The gap is at least a third of the diameter. In both
integrals the differences therefore cost a constant and
the first location costs $O_\psi(L)$ before multiplication
by $L^{-3/2}$ or $L^{-2}$ respectively.

For $\sigma^2=c_0 V>0$ and a smooth one-Lipschitz test
$h$, solve
$$
 \sigma^2g'(x)-xg(x)=h(x)-\mathbb Eh(\sigma G)
$$
with $G$ standard normal. Both $g'$ and $g''$ are bounded
by a constant depending only on $\sigma$. Indeed rescale
to variance one and center $h$. For $x\ge0$ use
$g(x)=-\int_0^\infty h(x+t)e^{-xt-t^2/2}\,dt$, and
reflect with opposite sign on the negative side. The
solutions agree at zero by centering. On $[0,1]$ use
$|h(x)|\le |x|+1$ and the equation. For $x\ge1$ let
$R=\int_0^\infty e^{-xt-t^2/2}\,dt$. Integration by parts
gives $0\le1-xR\le x^{-2}$ and Lipschitz continuity gives
$|g+h(x)R|\le1-xR$. Thus $g'=h+xg$ is bounded, as is
$g''=h'+xh+(1+x^2)g$ since $|x-(1+x^2)R|\le2/x$.

In $\mathbb E[Sg(S)]$ expand about the sum with each
corresponding term omitted, conditional on the partition.
The constant term vanishes by independence. The linear
term gives its conditional variance times the expected
derivative at the reduced sum. Restoring the derivative
at $S$ and bounding the Taylor remainder cost together
$O_\sigma(|w_i|^3)$ per term. Hence the normal comparison
costs at most
$$
 C_\sigma\left(\mathbb E|Q-\sigma^2|+
                      \mathbb E\sum_i|w_i|^3\right).
$$
Smooth approximation permits all one-Lipschitz tests.
Use (8) and then (6),(7). When $V=0$ the centered mesh
sum vanishes. This proves (4) in all cases. Equation (5)
uses $\mathbb E|\sigma G|=\sigma\sqrt{2/\pi}$ and the
identity in L15318. The conditional cosine formula follows
by scaling the sum by $1/p$ and using the normal
characteristic function.

Finally fix $n$. The constant Fourier mode contributes
$O((Ln)^{-1/2})$ by bounded variation and zero integral
of $\psi$. At mode $k\ne0$, geometric summation and
summation by parts bound the unnormalized profile sum by
$O_\psi(1/\|k/\Delta\|)$ with distance to the nearest
integer. For the nearest $m$ use L328 on
$(2m-k)\ln 2-m\ln 3$, of coefficient height $O(|k|)$.
It gives $\|k/\Delta\|\gg |k|^{-13.3}$, absorbing small
heights by irrationality. Smoothness gives summable
Fourier coefficients even after this polynomial loss.
Division by $\sqrt{Ln}$ proves uniform convergence to zero.
