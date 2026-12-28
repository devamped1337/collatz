---
name: theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/scales
desc: |
  Identify the joint laws from grid transitions and transfer
  them to centers sampled by length or by mass. Compute the
  smoothed powers, the two-sided Fourier energy and the gauge
  of projected and escaping sets.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/scales

***

Use (5)–(7) of the
[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_proof|proof]]
and the comparisons on the
[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/transitions|transition page]].
We first treat a fixed finite list with measure $\rho$.
Put $g_\epsilon^\rho(u)=\rho([u-\epsilon,u+\epsilon])/(2\epsilon)$.
All initial calculations concern the line. They use no
Subspace Theorem.

## 1. Power integrals and Fourier energy

Set $H=\log_2(1/\epsilon)$ and $L=H/\gamma$. For each fixed
interval $I$ and $s>0$, (6) of the proof gives
$$
 \sqrt L\,|\{u\in I:g_\epsilon^\rho(u)>s\sqrt L\}|
         \longrightarrow \frac{2\rho(I)}{\sqrt\pi}e^{-s^2}. \tag{1}
$$
Indeed take $j=\lfloor H\rfloor$, $q=1$ in that formula,
using $n_j/L\to1$. Pass to the centered averages by the
$L^1$ comparison for a bounded range of radius factors.
The integral of the excess has limit
$\rho(I)\operatorname{erfc}(s)$. The scaled lengths are
its negative right derivatives, so the two secant bounds
give (1). The same argument works on the whole line.
It gives uniform integrability at large thresholds for the
first power with measure $\sqrt L\,du$, since
$x\mathbf1_{\{x>2s\}}\le2(x-s)_+$.

Here is the extra estimate for higher powers. Take
$N=\lfloor H/\gamma+H^{.6}\rfloor$. By (11) of the transition
page the density differs in $L^1$ by $O_P(N^{-P})$ for every
$P$ from the centered average of $\rho_N$ restricted to
$|k-N/2|\le\sqrt N\ln N$. This uses also the row tail bound.
Both averages are $O(N)$ pointwise. For the limit this
follows from (2) of the proof on each fixed affine piece.
In the truncated row each label contributes $O(1)$ because
its lattice spacing equals the weight and is much smaller
than $\epsilon$. Interpolation thus makes the replacement
valid at every fixed power.

If the truncated density exceeds $u\sqrt N$ for large $u$,
at least half that value comes from
$|k-N/2|\ge c_1 u\sqrt N$, by choosing $c_1>0$ small in
the per-label bound. The integral of these outer contributions
is $O_P(e^{-c_2u^2}+N^{-P})$ by the row bound. The corresponding
scaled length above $u$ is therefore
$O_P((e^{-c_2u^2}+N^{-P})/u)$, and the truncated density
divided by $\sqrt N$ is $O(\ln N)$. This controls the upper
tail at every fixed power. At scaled values below $a$ the
$p$th power for $p>1$ costs at most $a^{p-1}\|\rho\|$
in scaled units. Integrate (1) between those cutoffs and
remove them to get
$$
 L^{(1-p)/2}\int (g_\epsilon^\rho)^p\,du
        \longrightarrow \frac{2\|\rho\|}{\sqrt\pi}
                                     \Gamma(1+p/2).         \tag{2}
$$

For $p=2$ Plancherel at radius $1/(2T)$ gives
$$
 B(T):=\int_{\mathbb R}|\widehat\rho(\xi)|^2
               \operatorname{sinc}^2(\pi\xi/T)\,d\xi
     =\frac{2\|\rho\|}{\sqrt{\pi\gamma}}\sqrt{\log_2 T}
                        +o(\sqrt{\log T}),
$$
using $\operatorname{sinc}(x)=\sin(x)/x$ and Fourier kernel
$e^{-2\pi i\xi u}$. If $A(T)$ denotes the integral with
the indicator of $[-T,T]$ instead, then for fixed small $a>0$
$$
 A(T)\le(1+O(a^2))B(T/a),\qquad
 B(aT)\le A(T)+Ca^2\sum_{j\ge0}2^{-2j}A(2^{j+1}T).
$$
The first bound gives $A(T)\ll\sqrt{\ln(2+T)}$ and the
sharp upper limit as $a\downarrow0$. With this bound the
sum term including its coefficient is $O(a^2\sqrt{\ln(2+T)})$.
The second inequality gives the matching lower limit.

Almost every address has a finite record list by the proof.
At each positive integer $y$ we can pass (2) to the full
list for $1<p<1/H_2(\beta)$. Indeed the upper bound in (2)
for a single strict section is uniform over addresses, by the
preceding lattice and tail bounds, including (11) of the
transition page for the empty prefix. The contribution from
a prefix $\alpha$ has smoothed $L^p$ norm at most
$$
 C_p w_\alpha^{1/p}
        (1+\log_2^+(w_\alpha/\epsilon))^{(p-1)/(2p)} .
$$
For $\epsilon>w_\alpha$ use the bounded mass of the strict
section and the norm of the averaging kernel. Otherwise
rescale to radius $\epsilon/w_\alpha$. Section 5 of the proof
gives $\sum w_\alpha^{1/p}<\infty$ in the stated range.
Since the weights are bounded, Minkowski's inequality controls
the tail after the normalization in (2). Pass through finite
lists and then increase them.

## 2. The joint limit under scaled length

Fix $0<t_1<\cdots<t_d$, let $H\to\infty$ and set
$L=H/\gamma$, $j_i=\lfloor H t_i\rfloor$. In the same
nested grid of spacing parameter one write
$$
           X_i=Q_{j_i}/\sqrt L,\qquad
           \epsilon_i=2^{-Ht_i}.
$$
For each nonempty subset of coordinates, test that each of
the chosen coordinates exceeds a given positive threshold.
On every fixed interval $I$ the limiting measure for these
tests under $\sqrt L\,du$ is
$$
       \frac{2\rho(I)}{\sqrt{\pi t_1}}\,
                  \mathcal L(Z_{t_1},\ldots,Z_{t_d}),        \tag{3}
$$
where $Z_{t_1}=\sqrt{t_1}R$ for $R$ of density
$2r e^{-r^2}$ on $r>0$. Thereafter $Z$ follows the
absorbed motion of variance rate $1/2$. We first establish
(3) only for these tests, since length outside the support
can be much larger on this scale.

For the first coordinate the formula follows as in (1)
directly on the grid. For successive coordinates write
$n=n_{j_i}$, $p=n_{j_{i-1}}$, $l=\lfloor n^{.9}\rfloor$.
For $b>0$ and any bounded function $W$ of earlier grid values,
(7) of the proof at threshold $s=b\sqrt{L/n}$ gives by
Brownian scaling
$$
 \sqrt L\int_I W\big(h_b(X_i)-
           P_{(n-p-l)/L}h_b(X_{i-1})\big)\,du=o(1).          \tag{4}
$$
Use linearity for bounded signed weights. Rounding $I$ to
earlier grid cells changes the scaled integral by
$O_b(\|W\|_\infty\sqrt L\,2^{-j_{i-1}})$.
The time tends to $t_i-t_{i-1}>0$.

Restrict first to $\{X_1>\eta\}$ with $\eta>0$. These
scaled lengths stay bounded, with known first marginal by
(1) on the grid. All coordinates are tight by
$\sqrt L\int X_i\,du=\|\rho\|$. In each subsequential
limit, test (4) against bounded continuous functions of
earlier values times the restriction. The kernel expectations
converge uniformly on compact ranges by the explicit kernel
and continuity at zero. Thus the conditional expectation at
the next time of each $h_b$ is the one from the absorbed
kernel. Positive rational $b$ suffice. These tests determine
a probability law on $[0,\infty)$ by right derivatives of
the mean truncation, including any atom at zero. This
identifies the entire restricted joint limit by induction.

To let $\eta\downarrow0$, note that
$$
 \sqrt L\int_{\{X_1\le\eta\}} X_i\,du
       =\int_{\{X_1\le\eta\}} Q_{j_1}\,du
$$
by nesting. The right side tends to zero in the iterated
limit since the mass above positive thresholds tends to
the full mass as the thresholds decrease. Indeed the
integral of the excess above $\eta\sqrt L$ tends to
$\|\rho\|\operatorname{erfc}(\eta/\sqrt{t_1})$ on the
whole line. Markov's inequality therefore removes the
restriction for any nonempty positive-threshold test.
The limiting coordinates have no positive atoms by the
kernel. The $L^1$ comparisons in the proof permit replacing
each $X_i$ by
$$
                g_{a_i\epsilon_i}^\rho/\sqrt L
$$
for arbitrary factors $a_i$ in a fixed compact positive
range. Indeed, the scaled length of each fixed-deviation
event is $o(1)$, so the positive-threshold limits agree.

## 3. Sampling by the measure

Give the grid length measure $\sqrt L\,du$ weight $X_d$.
The weighted limit is (3) multiplied by its last coordinate.
The upper truncation is justified by (6) of the proof,
as in (1). The first-coordinate restriction can be removed
by the nesting identity above. Its total on $I$ tends to
$\rho(I)$ since $\mathbb E Z_{t_d}=\mathbb E Z_{t_1}
=\sqrt{\pi t_1}/2$. Each transition preserves its starting
mean by stopped Brownian motion or by (3) of the transition
page. The new initial density and transitions are
$$
 \frac{4z^2 e^{-z^2/t_1}}{\sqrt\pi\,t_1^{3/2}},\qquad
                           (z/x)p_t^+(x,z)\quad(x,z>0).
$$
These are the radial densities of three independent Brownian
coordinates of variance rate $1/2$ started at zero. For the
second formula integrate the Gaussian with mean $(x,0,0)$
and density factor $(\pi t)^{-3/2}$ on a sphere of radius
$z$. The angular integral uses
$\int_{-1}^1e^{2xzv/t}\,dv$ and yields the difference of
exponentials in $p_t^+$.

We must justify taking the true center under $\rho$. Fix
$0<a<1/2$, sample $u_0$ under $\rho$ and add an independent
uniform displacement in $[-a\epsilon_d,a\epsilon_d]$ to get
$u$. Its density is $g_{a\epsilon_d}^\rho$, which differs
from $Q_{j_d}$ by $o(1)$ in $L^1$. Under this density the
differences of $X_i(u)$ from all the scaled averages at
radii $(1\pm a)\epsilon_i$ tend to zero in probability.
Indeed each fixed-deviation event has scaled length $o(1)$
and the weights $Q_{j_d}/\sqrt L$ have uniformly integrable
upper tails. Interval inclusion gives
$$
 (1-a)g_{(1-a)\epsilon_i}^\rho(u)
      \le g_{\epsilon_i}^\rho(u_0)
      \le(1+a)g_{(1+a)\epsilon_i}^\rho(u).
$$
A restriction to $I$ can move between the two centers at
vanishing cost by atomlessness. Take $H\to\infty$ and then
$a\downarrow0$, using tightness of the weighted law. This
proves the measure-sampling assertion in these coordinates.
The same proof works for arbitrary fixed compact ranges of
the radius factors, using a displacement no greater than
$a$ times the smallest radius. For a fixed finite list
both sampling limits are uniform over intervals by a finite
partition into intervals of arbitrarily small $\rho$-mass,
using the fixed-interval limits on the partition.

## 4. First visits and changes of coordinates

We record two transfer bounds. Suppose a finite positive
measure is a sum $\nu+\eta$. At radius $\epsilon$ the scaled
length $\sqrt L\,du$ of the set where
$g_\epsilon^\eta/\sqrt L>b$ is at most $\|\eta\|/b$ by
Fubini. Also the set of centers with
$$
           \eta(B_\epsilon(u))>b\,\nu(B_\epsilon(u))
$$
has $\nu$-mass at most $3\|\eta\|/b$. Indeed on any compact
subset take a maximal collection of centers separated by
more than $\epsilon$. Their closed balls cover the subset
with multiplicity at most three on the line or a fixed
circle at small radii. Sum the inequalities and use inner
regularity. These two bounds, summed over the finitely many
radii, allow positive remainders of arbitrarily small mass.
For length compare thresholds differing by $b$ and for
measure compare by a factor $1+b$, also discarding the
remainder as a sampling law. First send its mass to zero,
then $b$ to zero. Bounded continuous tests follow for finite
sampling measures from the positive-threshold tests and
the known total mass, since the limiting coordinates have
no positive atoms. The bounds work with any uniformly bounded
positive factors in the scaled length tests.

Consequently (3) and the measure result extend from finite
lists to the unrestricted measures of Section 5 of the proof.
At a nonperiodic positive target the first-visit offset
measure is already this full measure. At a periodic target
use Section 7 there, retaining all length-$P$ prefixes except
the one returning lap. At each remaining site approximate by
finite lists of records with strict tails. Prepending the
corresponding length-$P$ prefix still gives a disjoint finite
word list at the original target, since the first prefixes
are distinct and each residual record is unique. Thus both
limits apply to $\rho_y^{\rm first}$ by the same remainder
bounds, with no separation theorem for this step.

Under $u=1-r/y$ on offsets $r$ the measure
$\rho_y^{\rm first}$ becomes $y\lambda_y$, by (13) of the
proof. Dividing both lengths and masses by $y$ takes centered
averages to centered averages at radii divided by $y$.
The fixed factors are allowed by Sections 2 and 3.
For $\lambda_y=\kappa u\,\mu_y$ on the common compact
positive mark range, we have
$$
 \frac{g_{\epsilon_i}^{\lambda_y}(u)}{\sqrt L}
   =(1+O(\epsilon_i))\frac{\gamma^{3/2} u\ln2}{\sqrt H}
                             g_{\epsilon_i}^{\mu_y}(u)
$$
wherever either side is nonzero, using $\kappa=\gamma\ln2$.
The bounds on the mark range are those of
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]].
For length, convert $\sqrt L$ to $\sqrt H$ in (3) to get
$$
           \frac{2\gamma^{3/2}}{\sqrt{\pi t_1}}
                                     \int_I u\ln2\,d\mu_y.
$$
For sampling under $\mu_y$, divide by $\kappa u$ using
interval approximation. This proves the two asserted laws
for all positive-threshold tests on the line at a fixed $y$.

For the real log coordinate $z=-\log_2 u$ a radius
$\epsilon_i$ pulls back to radii
$(1+O(\epsilon_i))u\ln2\,\epsilon_i$ on either side.
Partition the compact mark interval into short intervals,
on each bounding $u\ln2$ above and below by constants of
ratio tending to one as the mesh decreases. Sandwich all
the balls simultaneously by the corresponding fixed radius
multiples using a further arbitrarily small margin. After
division by $2\epsilon_i$ the factors in these bounds agree
with $u\ln2$ to the same relative accuracy. The length
Jacobian $1/(u\ln2)$ cancels the factor in the integral
above. Taking the limit in $H$ and then refining the
partition transfers the limits for positive thresholds.
Endpoints cause no mass by atomlessness and can be removed
in strips of arbitrarily small limiting mass by the
one-coordinate positive-threshold bound. The same method
works for translations and dilations of the mark law.
In particular a dilation by $b\in[D_*,1]$ just changes
the radii to $\epsilon_i/b$ in the normalized line tests,
and gives a translation on the log line. Here $D_*>0$ is
a common lower bound for all marks in use.

## 5. Projection, uniformity and total length

Use the finite-place rational Subspace Theorem over
$\mathbb Q$ at infinity, 2 and 3 for the separation and
neighborhood inputs from here on. To sum finitely many
mutually singular measures with the stated limits, first
restrict them to disjoint compact sets retaining all but
arbitrarily small mass. These compact sets have positive
pairwise separation for nonempty pairs. For a sufficiently
small largest radius all nonzero ball averages of the
restricted measures therefore come from at most one of
them at any center. The transfer bounds of Section 4 apply
to the discarded parts for the separate measures and for
their sum. Comparing thresholds with a fixed margin, then
sending the omitted masses and the margin to zero, shows
that the positive-threshold formulas add. This argument
needs no estimate on intersections of closed supports.

For any fixed circumference $P>0$ cut the real log range
into the finitely many sheets for projection modulo $P$.
The restricted laws follow by cutting small endpoint strips
as above. Two distinct sheets are mutually singular after
projection by
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174 (1)]].
A common part on the log lifts would be a common part of
the first-visit measure and a dilation by $2^{kP}$ for a
nonzero integer $k$. At a multiple of three the law is
zero. The finite sum argument gives the projected tests.

For clarity we specify the two uniform approximations used
for moving targets and escaping families.

* By the [[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_proof|last part of L15106]],
  for each fixed cutoff $R_0$ there is a finite collection
  of targets. Every $\mu_y$ has as positive submeasure
  either zero or a dilation of one of their measures by a
  factor in $[D_*,1]$, leaving mass $O(R_0^{-\eta})$ for
  some absolute $\eta>0$. This uses the earliest common
  site reached by the visitors through $R_0$ for a
  nonperiodic target. The finitely many reached periodic
  targets can be used themselves. The submeasure bound
  follows from actual inclusion of visitor sets.
* For a union $A$ of escaping components put
  $D(x)=\lim_n x3^{J_n(x)}/(2^nT^n x)$. The
  [[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_proof|measure argument of L15107]]
  takes one unit $v$ prime to six downstream of the members
  through $R_0$ in each component they meet. Keep the
  representatives belonging to $A$. Their visitor sets are
  disjoint. The limiting mark measure $m_A$ on the line
  has submeasure
  $$
             m_{A,R_0}=\sum_v (u\mapsto D(v)u)_*\mu_v .
  $$
  The omitted mass tends to zero uniformly in $A$ as the
  cutoff increases. Only finitely many subfamilies occur
  at each fixed cutoff. On the circle of circumference
  $\log_2(4/3)$ the projected translates are mutually
  singular by the disjoint-branch argument in
  [[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_proof|the proof of L14174]]
  used in L15107. They come from different components.
  The projected $m_A$ is $\tau_A$ with support $S_A$.

Each fixed collection gives uniform estimates over its
allowed dilations or translations and intervals or arcs by
the preceding radius comparisons and finite partitions.
The bounds of Section 4 give uniform additive errors on
letting $R_0\to\infty$. This proves the measure formula
and the length formula for all positive-threshold tests.

For the total scaled length on the closed neighborhood
at $\epsilon_1$ use
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]]
with constant test one and binary resolution $Ht_1$. In
these units it gives exactly
$2\gamma^{3/2}\int_I g\,d\mu/\sqrt{\pi t_1}$ for either
closed set in each regime, with uniform additive $o(1)$.
A nonempty positive-threshold test already requires the
center to belong to this neighborhood, since every other
radius is smaller. The total mass and the positive upper
orthants on all subsets of coordinates determine the law,
including the mass on coordinate faces at zero. Tightness
for length also follows by Fubini on each coordinate and
the bounded total masses. Thus bounded continuous tests
give the claimed uniform formulas. For instance one can
pass to subsequences where the bounded scalar coefficients
converge and use the uniquely determined weak limit there.
There is no assertion of a path-space limit.

## 6. Gauge on phases and escape

For a positive interval where the log map is injective,
the gauge scales locally by $1/(u\ln2)$. Indeed
$h(br)/h(r)\to b$ for fixed $b>0$, so two bounds on the
absolute derivative bound the ratio of the image and
original gauge measures by the same constants, by applying
the cover inequality in both directions. Partition and
refine to integrate the derivative. By Section 7 of the
proof the gauge on the real log image of $K_y$ or $K'_y$
is therefore the log image of $\mu_y$ times
$$
              C_*=\gamma^{3/2}/\sqrt{\ln2}.
$$
On each sheet the projection preserves this identity, and
the sheet measures are mutually singular as above. On the
intersection of two closed pieces the restricted gauge
measure is dominated by each of the two measures times
$C_*$. It is therefore zero. Endpoints are gauge null,
so summing gives the projected gauge identity. This
separation uses the finite-place hypothesis of Section 5.

For the entire escaping closure, first take the finite
visitor sets in the second approximation of Section 5.
The corresponding projected first-visit supports lie in
$S_A$ since their measures are dominated by $\tau_A$ and
$S_A$ is its closed support. Their translated laws are
mutually singular. The exact gauge on their union is $C_*$
times the projected $m_{A,R_0}$. Increasing the cutoff
gives the lower bound on every Borel restriction of $S_A$.

For the upper bound consider the **line** closure of
$\{D(x):x\in A\}$. The product on an escaping orbit is
exactly $D(x)$ by telescoping. Thus
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316 (1)]]
bounds the gauge on the closure by a constant times $m_A$.
The countable union of the supports of the individual
dilated laws from integer cutoffs has full $m_A$-mass by
the approximation. The rest of the line closure is therefore
gauge null. The map to the log circle is Lipschitz on the
common compact positive mark range, so this null set still
has zero gauge cost after projection. The image of the line
closure equals $F_A$ by compactness.

Each projected piece has restricted gauge equal to $C_*$
times its projected law, and that law is dominated by
$\tau_A$. Partition the countable union into disjoint Borel
pieces in enumeration order and sum this domination. It
gives the upper bound $C_*\tau_A$ on $F_A$. Together with
the lower bound and $S_A\subseteq F_A$ this proves both
identities. Finally
[[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]]
gives $B(\mathcal S)=S_E\cup\{0\}$ for all escaping starts
$E$. The singleton costs zero. The total gauge there is
$C_*$ times the natural density of escape.
