---
name: theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_proof
desc: |
  Carry every probe to the same cut. Reverse a pair of
  killed paths with a reflected point between them by an
  exact transpose on a staggered lattice. Occupation at
  the two faces identifies the two reflection terms.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_index|L15798]].
The first three sections derive the law of a collection
of tests under the oriented measure. Sections 4 and 5
identify it by Brownian reflection. Section 6 adds the
occupation sums.

## 1. Weight of a prefix

For an affine row $h(v)=3^d v+r$ write $L(d,r)=d(e,h)$
and $F(r)=L(0,r)$. The $d$ inside $L$ is a degree. Under
Haar probability expose $n$ low bits of $u$. With
$v=T^n u$ the row of $g$ becomes
$$
 T^n(gu)=3^{D_n}v+I_n,\qquad
 D_n=a+J_n(gu)-J_n(u),\qquad W_n=L(D_n,I_n).
$$
Both $D_n$ and $I_n$ are fixed by the bits. The unused
quotient enters $v$ with odd slope, so $v$ is Haar
conditionally. Under $\mu$ a prefix has the factor
$2^{-n}$ times the measure in $v$. The rows retain
their labels under this restart since their degrees
shift by a common count.

By the signed and unsigned masses in
[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|L15796(a,b)]]
the mass of $A$ is $m_A=(L(a,I)+a)/2$. Its normalized
prefix law relative to Haar has density
$$
 W_n^+/m_A,\qquad W_n^+=(W_n+D_n)/2.                         \tag{2}
$$
Here $W_n\ge |D_n|$ and $\mathbb E W_n=L(a,I)$.
Consequently $W_n^+-(D_n)_+$ tends to zero in first
mean by the definition of $L$.

In fact both orientations have positive mass. After
exchanging the rows if necessary, take the initial
degree nonnegative. At a tie with nonzero displacement
each step while the displacement is even multiplies
it by $1/2$ or $3/2$ according to the common parity.
Its binary valuation falls by one each time. Once it
is odd, a fair step gives either sign. For positive
initial degree some finite prefix attains degree one
with an odd
intercept. Indeed fair merger occurs almost surely by
the survival estimate below, and before the first tie
a move from one is required. With odd intercept $r\ne1$
a lower odd bit gives a tie at displacement $(r-1)/2$.
For $r=1$ the lower bits $0,0,1,1$ lead successively
to states $(2,2),(2,1),(1,-1),(0,-1)$. Thus a negative
gap has positive probability at some finite date. Each
adjusted difference is a martingale since both next
parities are fair. Its expected negative part cannot
decrease. This proves strict excess of $L$ over the
absolute initial degree.

We use the estimates in Sections 2 and 3 of
[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_proof|the proof of L15797]].
For our fixed pair the probability of no counted merger
by $n$ is $O_g(n^{-1/2})$. The positive scaled gap has
the following fair limit of finite measures on $x>0$,
including first moments,
$$
 \sqrt n\,\Pr(D_n/\sqrt n\in dx)
 \ \longrightarrow\ \frac{2m_A}{\sqrt\pi}\,2x e^{-x^2}\,dx .
$$
For $3^k r\in\mathbb Z$, $k\ge0$, write
$H(r)=k+\log_2(2+|r|)$ using the least such $k$.
Then $F(r)\ll1+\sqrt{H(r)}$. Finally the pure row
replacement by the step profile gives
$L(d,0)=|d|+o(|d|)$ as $|d|\to\infty$ by adding the
two orientations. In particular
$$
 |L(d,r)-L(d,0)|\le F(r),\qquad L(d,0)\ll 1+|d|.             \tag{3}
$$
The inequality uses right invariance of the distance.

At $n/N\to s>0$, weighting the fair positive gap by
$(D_n)_+/m_A$ in (2) gives a limiting gap with density
$$
 \frac{4x^2}{\sqrt\pi\,s^{3/2}}e^{-x^2/s}\mathbf1_{x>0}.     \tag{4}
$$
For the prefix state we also have
$H(I_n)=O_g(|D_n|+\ln n)$ except on a set of fair
probability $O_g(n^{-12})$. Indeed each real word
offset starting at zero has mean $n/4$ by the affine
recursion with fair bits. Keep both offsets below
$n^{20}$ and the fixed displacement multiplier
$3^{J_n(gu)}2^{-n}$ below one, with $J_n(gu)$ large
enough to clear the original denominator. This costs
the stated probability by Markov and binomial bounds.
The remaining denominator divides
$3^{\max(0,-D_n)}$ by the affine formula and binary
integrality. Deterministically $H(I_n)=O_g(1+n)$.
Thus the exception is negligible even with (2).

For either centered count let $M$ be its maximum
absolute increment from date $l$ through $2l$. Under
Haar, conditionally at $l$, $\Pr(M>K\sqrt l)\ll
e^{-cK^2}$ for $K\ge1$ by fair increments. The weight
at $2l$ vanishes on merger by $l$. Else (3) bounds it
up to a constant by
$$
 |D_l|+|D_{2l}-D_l|+O_g(\sqrt l).
$$
Use $\mathbb E|D_l|\le L(a,I)$ for the first term.
For the second apply conditional Cauchy-Schwarz and
the conditional second moment bound $l$. For both
remaining terms use survival through $l$. This gives
$O_g(e^{-c'K^2})$ under (2). Summing expected maxima
on dyadic blocks, including the first bit, bounds the
expected suprema of the scaled paths on $[0,\epsilon]$
by $O_g(\sqrt\epsilon+N^{-1/2})$.

## 2. Paths from a positive date

First consider any fixed finite list of rows
$3^{d_j}v+I_j$ on fresh Haar $v$ over a block of
length $l$ with $l/N\to h>0$. Suppose $d_j/\sqrt N$
converge and $H(I_j)=o(N)$. After centering counts
by half the elapsed time, including $d_j$ and scaling
by $\sqrt N$, the paths converge to coalescing
Brownian motions of variance rate $1/4$ from the
limiting positions. This includes ties at the start.

Indeed for a row and its copy without $I_j$ the
absolute count difference is a submartingale with
final mean at most $F(I_j)$. The chance its maximum
exceeds $\eta\sqrt N$ is $o(1)$ by (3) and the
translation estimate. For the pure list use
[Coalescing rows](../../../../../paper/parts/p02_two_starts/several_tracks.tex).
Take its size parameter $\lfloor\gamma N\rfloor$,
$\gamma=1-(\log_2 3)/2$, its shifts $d_j$, one word
and all coefficients one. Absorb the common power
$3^{r_0}$ by an invertible change of the fair word.
All rows are in one group. Divide its space scale
by two. The resulting time and space factors are
asymptotic to $1/N$ and $1/\sqrt N$. The sequential
statement gives uniformity on compact sets of scaled
degrees with a common $o(N)$ height bound, by passing
to subsequences.

One can iterate over fixed consecutive blocks and
insert new rows at their ends. Multiplying a current
site by $3^k$, $|k|=O(\sqrt N)$, adds $k$ to its
adjusted count and changes log height by $O(\sqrt N)$.
Between insertions, in coordinates relative to the
identity trajectory the intercept updates to
$$
 3^{J_l^{(j)}}2^{-l} I_j+b_j-3^{d'_j}b_e ,
$$
where $d'_j$ is the new relative degree and $b_j,b_e$
are word offsets. A denominator exponent is bounded
by the larger of the old one and $(-d'_j)_+$ since
the result belongs to $\mathbb Z[1/3]$. The scaled
degrees are tight by fair marginals. The multiplier
is at most one with probability tending to one and
the offsets have mean $l/4$. Thus heights remain
$o_{\Pr}(N)$ and are deterministically $O(N)$ for
the indicated inputs. These bounds allow discarding
events of vanishing probability before each application
of the sequential result. Given the list history at a cut, the remaining
identity site is again Haar. This proves the joint
claim with the new paths started at the indicated
displacements.

Now expose the prefix up to $s>0$ with (2). By (4)
and the height estimate we may restrict the gap
divided by $\sqrt N$ to a compact subinterval of
$(0,\infty)$ and the height to $O(\sqrt N+\ln N)$
at arbitrarily small loss. The starting $W^+/\sqrt N$
differs from the scaled gap by $o(1)$ there. Sample
fresh fair bits until a fixed later date $t$.
To restore (2) multiply by the terminal $W^+$ divided
by this starting $W^+$. The terminal $W^+/\sqrt N$
differs from the positive part of the final scaled
gap by $o(1)$ in first mean, uniformly on the retained
prefixes. Use (3), the tight degree and height bounds,
and uniform integrability from the deterministic
$O(N)$ height bound and bounded second moments of
the scaled degrees.

The two limiting paths therefore move as independent
Brownian motions killed on meeting, weighted by the
final gap divided by the starting gap. Coalesced
endpoints receive zero weight. This gives tightness
away from zero, hence full tightness by Section 1.
In any subsequential limit the sum increment from
$s$ to $t$ is normal of variance $(t-s)/2$, independent
of the state at $s$ and the gap on that interval.
Indeed killing and weighting involve only the gap.
Letting $s\downarrow0$ identifies the entrance uniquely.
At each $s>0$ the sum is normal of variance $s/2$
independent of the gap (4). Denote the resulting
density of the outer positions $y<z$ by $\rho_s(y,z)$.

## 3. Tests at different dates

Use $b=0$ as the section for tripling. By L15796(b)
the measure is the product of its probability there
with counting measure on levels $j=b$. On a section
point $w$ put $P_j=p_{S^j}(w)$. This profile differs
from $\mathbf1_{j\ge0}$ at only finitely many indices.
The number of switches is integrable since summing
$|P_{j+1}-P_j|$ over levels and integrating gives
$L(1,0)$.

At $n/N\to s>0$ and $k=\lfloor r\sqrt N\rfloor$,
the threshold events at date $n$ satisfy, up to
probability $o(1)$,
$$
 \mathbf1_{\{U_N\le r\}}=p_{S^k}(T^n u),\qquad
 \mathbf1_{\{V_N\ge r\}}=p_{S^{-k}}(T^n(gu)).                \tag{5}
$$
Indeed both starts have normalized anchor laws on
their respective components, the second by the change
of variable $u\mapsto gu$. By the global transfer in
[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_index|L15797]]
each law at date $n$ is within $o(1)$ in first norm of
$2(\pi n)^{-1/2}e^{-b^2/n}\mathbf1_{E_i}\,d\mu$.
For a fixed profile the translated errors cover only
finitely many levels, with one more for rounding.
The maximum level weight tends to zero and the sum
of weights is bounded. Integrate by dominated
convergence. This argument needs no integrability of
the width of the exceptional levels.

For a finite list of probes in (5), require them all
to be upper. Such intersections determine all joint
binary probabilities. Start at the first observation
$s$ and use the fresh fair blocks in Section 2 up
to a common terminal date $t$, possibly $s$. Carry
all rows through that date. With scaled centered
terminal positions $y',z'$ and probe positions $c'_j$,
the remaining oriented mass with the probes, divided
by $\sqrt N$, differs in first mean by $o(1)$ from
$$
 \int_{y'<x'<z'}\prod_j\mathbf1_{\{x'<c'_j\}}\,dx'.           \tag{6}
$$
For a reversed or zero outer gap use zero. To see
this, replace each terminal row by the pure power
with the same relative degree. A changed label costs
at most $F(I_j)$ in mass. Section 2 makes the scaled
cost negligible. On the section replace the translated
profiles by steps. For each fixed profile the count
error is bounded by the number of tests, including
the outer two, times the size of its finite exceptional set, uniformly in
translations. For domination bound the true count
by the absolute outer degree gap times the switch
count, using the two outer labels alone. The ideal
count is at most that same absolute gap. After scaling
this suffices on bounded gap ranges. Larger gaps are
controlled by the second moment estimate. For the
ideal step, an integer cut $-b$ lies strictly above
the lower relative degree and at most every upper
degree. Counting gives (6) on translating by $y'$
and scaling.

Thus on $[s,t]$ start the two outer motions with
density $\rho_s(y,z)$, kill on contact, and let
inserted tests coalesce with each other and with
the outer motions. Integrate one terminal cut with
Lebesgue measure between the surviving endpoints.
Divide by $z-y$ at time $s$, as prescribed by (2).
There is no separate factor at another test date.
This also works with bounded continuous tests of
the outer paths, by Section 2 and continuity of the
length in (6).

## 4. Comparing a forward test with a backward cut

First fix continuous bounds on a compact interval
with strictly positive minimum separation. To reflect
a continuous driver starting inside the closed bounds,
subtract the driver from both bounds. The correction
starts at zero. On a short interval let the correction
rise to the running maximum of the lower bound if
needed, or fall to the running minimum of the upper
bound if needed. More precisely, at each time project
the correction at the left endpoint onto the interval
between these running extrema. Choose the subdivision
so the oscillation of each shifted bound on each piece
is less than a quarter of the minimum separation.
The extrema are then strictly ordered and at most
one push is needed per piece. This gives continuous
nondecreasing inward pushes, each growing only on
its own face. Uniqueness follows since a positive
difference of two corrections cannot increase there,
and likewise for a negative difference in absolute
value. Their separate pushes are unique by separation.
The construction proves continuity under
uniform approximation at these data, also for the
two pushes. It works for step approximations with
projection at each jump, on the same subdivision
for all sufficiently close approximations. In
particular a starting point on either boundary is
allowed.

Give the outer paths priority in the coalescing
system. Conditional on them, an inside test follows
free Brownian motion until it touches a boundary,
then follows that boundary. To require several
active tests to finish above a common point it
suffices to use their lowest position by order
preservation. Its law is the single test law, by
giving this test priority after the two outer ones.
A test initially outside has a determined result
against any interior cut.

On an interval of length $h$ take the forward free
test $c+w(v)$ and run the cut backwards from $x'$
with driver $x'+w(v)-w(h)$ for $v$ decreasing from
$h$ to zero. Reflect this driver inside the bounds.
Its increments in reverse time have the same
Brownian law. Up to the first forward contact the
difference of the reflected point and the free test
can decrease in backward time only on the upper
face, where it is positive before that contact.
It can increase only on the lower face, where it
is negative. Hence its weak sign at first forward
contact persists back to zero. At a lower contact
it is nonnegative and at an upper contact it is
nonpositive. With no contact start the comparison
at the terminal point. Thus the forward test ends
above $x'$ exactly when the backward cut ends below
$c$, apart from equalities.

Use this rule from the last interval to the first.
Conditional on earlier test histories, the lowest
incoming test suffices on the next interval. The
backward comparison places a single new cut below
all those incoming positions. Include new tests at
that date by taking the minimum with their positions.
This constructs one reverse driver over successive
intervals, without requiring independent drivers for
simultaneous comparisons.

Here is why equalities can be discarded in this
integrated calculation. The outer Brownian path
measure from Lebesgue measure killed on contact is
invariant under reversal, by symmetry of independent
Brownian increments and reversal of the survival
event. The initial weight $\rho_s(y,z)/(z-y)$ is
applied at its original end. One can first restrict
positions to bounded sets and the gap away from zero,
then exhaust. In reverse time, from any terminal cut,
a motion reflected between two such free outer paths
is almost surely strictly inside at a fixed positive
elapsed time before killing. If on a face, then on
some final interval with rational left endpoint it
has avoided the opposite face. Its difference driver
with that face, a Brownian motion of variance rate
$1/2$, would have an extremum at the right endpoint,
a null event by reflection. The triple has a density
there since, on being interior, there is some final
interval with rational left endpoint without pushes.
Drop the no-push restriction to bound a null-set
probability by that for three free increments.
These arguments hold after the outer weighting.
Thus the cut avoids prescribed displacements of
the current bounds. For equality with a test carried
from earlier dates, condition at the cut date.
The earlier test and outer history use only earlier
increments. In the reversed outer measure the joint
law of the cut and both current positions has a
density by the preceding argument, or by terminal
Lebesgue integration. Conditional on those positions,
the earlier history is independent of the cut.
This also rules out equality there.

## 5. Transposing the three paths

We give a direct proof of the two-level duality in
[Warren (10)](https://arxiv.org/pdf/math/0509720#page=4).
Let $Q$ start at $(y,x,z)$ with $y<x<z$. Run the
middle Brownian motion freely and reflect the two
outer ones off it. For $\widehat Q$ run the outer
ones freely until they meet, kill there, and reflect
the middle motion between them. Use independent
drivers of variance rate $1/4$ in each construction.
With Lebesgue initial measure, the forward path
measure of $Q$ on any compact interval is the reverse
of that of $\widehat Q$ surviving the interval.

To prove this take lattice spacing $\lambda$. Use
integer sites in lattice units for $y,z$ and
half-integer sites for $x$, keeping $y<x<z$.
Each of the six signed moves has its own clock
of rate $1/(8\lambda^2)$.

* Forward, an outer move crossing $x$ is blocked.
  The middle always moves and pushes the outer site
  by one if necessary.
* Backward, a middle move crossing an outer site is
  blocked. Each outer move is free, killing if the
  outer sites coincide, otherwise pushing the middle
  by one if necessary.

Every solo move is reversed by a solo move. A forward
push of an outer site is undone by a backward push
of the middle at the same adjacency. Conversely
each surviving backward push reverses such a move.
There is one blocked attempt on each side per
adjacency. Even when $z-y=1$ both chains have two
blocked attempts. The two backward killing attempts
are included in the exit rate. Thus for the embedded
chain of all attempts the two kernels are transposes
on surviving states, including the diagonal. Multiplying
the kernels along a time grid and using the common
Poisson clock proves the reversal with initial mass
$\lambda^3$ per state.

For clarity, the free walk convergence follows from
independent increments with characteristic exponent
$(\cos(\lambda u)-1)/(4\lambda^2)$ per coordinate.
The fourth centered moment over length $h$ is
$3h^2/16+\lambda^2h/4$. The fourth moment maximum
inequality on successive intervals of length $h$
bounds the chance of oscillation exceeding $\eta$
on any of them by $O_t((h+\lambda^2)/\eta^4)$.
Hence convergence is to continuous Brownian paths.
Forward reflection is continuous by running extrema,
using the lattice clearance $\lambda/2$. In reverse,
the survival indicator converges from each strictly
ordered start since the minimum free gap has no atom
at zero. The lattice free gap cannot cross zero
without hitting it. On survival the limit has positive
minimum separation, so Section 4 applies with the
same vanishing clearance. Test the path identity
with bounded continuous functions supported on
compact sets of both endpoint triples in the open
chamber. Sequential convergence and Riemann sums
give the identity there. Neither process charges
a boundary at a fixed positive time on survival.
For the forward process this follows from the
one-sided running extrema of the two difference
drivers, and for the reverse from Section 4. Exhaust
the chamber to obtain the asserted measure identity.

Apply this single reversal to Sections 3 and 4.
For the outer paths killed from Lebesgue measure,
integration over the terminal cut followed by
reflection backwards gives precisely the reversed
$\widehat Q$ measure. Weight by $\rho_s(y,z)/(z-y)$
at the chronological start. Transposing leaves
the forward process $Q$ starting with density
$$
 \frac{\rho_s(y,z)}{z-y}\mathbf1_{\{y<x<z\}}\,dy\,dx\,dz.    \tag{7}
$$
This is a probability measure. In particular the
middle point at $s$ is uniform given the two outer
positions. Equivalently, conditional on the outer
paths on $[s,t]$, start the reversed motion uniformly
at $t$ and use a fresh driver. This description is
unchanged conditionally by any integrable nonnegative
reweighting of positive mean depending on the outer
paths alone.

At time $s$ all three coordinates in (7) tend to
zero in probability as $s\downarrow0$ by Section 2.
The forward construction from any initial triple
depends continuously on its positions and driving
paths by the running maxima. Thus on letting $s$
decrease to zero the law is that of $(Y,X,Z)$ in
the statement. This works at every fixed positive
list of times, with the observation interval
enlarged to include an earlier $s$ if necessary.
It gives (7) at every positive starting time by
consistency, hence also the conditional assertion.
The upper tests in (5) now say $X<Y+r$ and $X<Z-r$
respectively. Their equality cases have probability
zero by (7). Mixed threshold probabilities therefore
identify the two gap readings in (1) jointly with
the outer paths. Only their finite-dimensional
distributions were required.

## 6. Identifying both pushes

The joint limit for each single component in L15797
identifies its limiting additive functional as its
integral times the one-sided occupation density of
the corresponding gap at zero. In detail its marginal
gap has law $|B|/\sqrt2$ for standard Brownian $B$.
The limit of time in $[0,h)$ divided by $h$ is
$2\sqrt2\,L^0(B)$ in the occupation convention of
that result. This is a function of the continuous
gap path. To apply that fact jointly, take any
subsequence and use coordinate tightness for the
counts and additive paths. Adjoin the two readings
at all positive rational times and the prescribed
finite list, by diagonal extraction. Section 5
identifies these readings with restrictions of
continuous paths. L15797 applied to each normalized
anchor identifies the joint marginal of its readings
and its additive path. The readings at rational
times determine the continuous extension. Thus both
occupation identities hold on the same limiting
space. This argument uses no path tightness of the
prelimit readings.

We verify the factor relative to a regulator. Each
forward gap is a Brownian driver of variance rate
$1/2$ with inward push $R$ at zero. In reverse,
on a surviving interval away from time zero, it
has the same variance rate before killing under
the free outer law, with an additional opposite
push possible only at the far face. Stop before
the outer separation falls below $a>0$ in this
latter calculation. For $0<h<a$ apply the quadratic
change of variables formula to the gap $G$ with
$$
 F_h(w)=\frac{(h-w)_+^2}{2h}\quad(w\ge0)
$$
extended linearly below zero. Its derivative at zero
is $-1$ and at the far face it vanishes. Thus over
an interval of length $l$ up to the stop,
$$
 F_h(G_l)-F_h(G_0)
 =\int_0^l F_h'(G_v)\,dM_v-\Delta R
   +\frac1{4h}\int_0^l\mathbf1_{\{0\le G_v<h\}}\,dv,          \tag{8}
$$
where $M$ is the Brownian part and $\Delta R$ is the
inward push on this interval. For fixed $h$ this
follows by smoothing at the two joins. The derivatives
converge uniformly and the bounded second derivatives
converge off $0,h$. Neither level has positive
occupation time by the fixed-time densities above.
For smooth functions the formula follows by Taylor
summation, with squared Brownian increments giving
half the time by their second and fourth moments.
The finite variation terms have zero quadratic
variation after bounding their total variation by
localization.

The left side is bounded by $h/2$. The stochastic
integral tends to zero in second mean since its
second moment is at most half the expected time
below $h$. This proves that the one-sided occupation
density is four times the push. In reverse, exhaust
positive separations and transfer convergence in
probability by the absolutely continuous weighting
of Section 5, first restricting initial positions
to bounded sets. Time spent in a strip is invariant
under reversal. Hence on each $[s,t]$ with $s>0$
the corresponding backward and forward pushes agree
in total, simultaneously on subintervals by taking
rational endpoints and continuity. The forward
calculation applies from zero. It gives the two
coefficients in (1), and addition recovers the two
outer drivers as claimed.
