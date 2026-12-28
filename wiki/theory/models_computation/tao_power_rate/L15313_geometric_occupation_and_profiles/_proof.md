---
name: theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles/_proof
desc: |
  Insert a particle at each sampled height. Transfer the
  resulting finite histories before passing to whole profiles.
  Use random block weights to prove absolute continuity.
tags: []
sources: []
created: 2026-12-25T22:04:49Z
updated: 2026-12-25T22:04:49Z
---

# theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles/_proof

***

Use [[theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles/_index|the notation of the claim]].
The paper inputs below are from `paper/parts/p02_two_starts`.
Write P for `polynomial_samples.tex`, E for `erased_digits.tex`,
R for `several_tracks.tex` and G for `geometric_progressions.tex`.
The finite-place rational Subspace Theorem enters through P,
`prop_sparse_polynomial_words`, via `eng_separation` (b) and (d) in
`paper/parts/p07_machinery/separation_lemmas.tex`. We use only
fixed positive integral linear forms in one variable.

## Reduce to labels and positive integral slopes

Choose $F=\{1,\ldots,B_0\}$ containing every defect of the mark.
Use the completed label $\Lambda$ of R, `tracks_label`.
This records the first
site in $F$ visited, starting at date zero, or the eventual
meeting component when there is no visit. Two integers belong
to the same component if their paths meet, possibly at different
dates. Give nonpositive inputs
a separate null label. The label set is countable. By R,
`tracks_labels_and_marks` and `tracks_label_densities`, its law
on uniform positive integers through $X$ tends in total variation
to a law $\nu$, and $f$ is a bounded function of the label.
This gives the natural law $\mu$ of
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]].
All products below can first be tested with indicators of
subsets of the positive-input labels. Extend each indicator by
zero at nonpositive integers to obtain a mark. The null label
has vanishing probability at the sampled heights.

For the sampling law it suffices to take $U$ uniform on a fixed
interval $J=[a,b)$ with $0<a<b<\infty$. Finite mixtures of these
laws approximate every fixed density in first norm, and applying
any sampling map contracts total variation. In this paragraph all
parameters except $k$ are fixed. For $p_0=2^u3^v$ with $u,v$
nonnegative integers and $c>0$,
$$
 \Pr\{\Lambda(\lfloor p_0cUr^k\rfloor+d)
             \ne\Lambda(\lfloor cUr^k\rfloor)\}
       =O_{J,c,p_0,d,F}(k^{-1/2}).                         \tag{1}
$$
Indeed put $y=\lfloor cUr^k\rfloor$ and
$l=\lfloor k(\log_2 r)/2\rfloor$. Each residue of $y$ modulo
$2^l$ has mass $O(2^{-l})$ by counting lattice points, and this
remains true for $p_0y$ with a factor at most $2^u$ in this
bound. For each possible $e\in d+\{0,\ldots,p_0-1\}$ compare
$p_0y$ with $p_0y+e$. Also compare $y$ with $3^v y$.
For a pair $x,3^v x+I$ the test for equal sites and adjusted
counts at step $l$ depends only on $x\bmod 2^l$. In fact
adding $2^l n$ leaves the two count words unchanged and, when
the first count exceeds the second by $v$, it shifts the
endpoints equally. Thus
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failure by $O(l^{-1/2})$ in each comparison, using gap
zero in the translated pairs and skipping identical inputs.
Sum over $e$ without conditioning on it. All paths stay above
$F$ for $l$ steps since $Tx\ge x/2$ and the starts have order
$r^k$. Also $u$ exact halvings take $p_0y$ to $3^v y$ above
$F$. This proves (1).

For a finite list take a common denominator $D$ and write
$Dc_i=2^{u_i}3^{v_i}C_i$ with $C_i$ prime to six. Use (1) with
$c=C_i/D$. The new arguments are $\lfloor C_i U' r^{k_i}\rfloor$
where $U'=U/D$ is uniform on $J'=J/D$. Equality of $C_i$ is
exactly membership in the same group.

## Insert particles at the sampled heights

The fixed polynomial statement of L14138 alone does not apply
to arguments whose relative scales change with $N$. We detail
the application of the intermediate estimates of P.

Put $\gamma=1-(\log_2 3)/2$, so $\log_2 r=2\gamma$.
For each fixed label test we may replace $k_i$ by the nearest
integer to $Ns_i$, rounding ties alike. By G, `lem_row_shifts`,
on $[0,b/D)$ the cost in first mean is
$O(\sqrt{(1+|k_i-Ns_i|)/N})=o(1)$, using starting height
$2\gamma k_i+\log_2(C_i b/D)$ and shift $o(N)$. Restriction
to $J'$ costs a fixed factor.

Fix an integer $M>2\max_i s_i$. Set
$$
 L=MN,\quad X=r^L,\quad H=\log_2 X=2\gamma L,\quad
 m=\lfloor XU'\rfloor,\quad Q_i(m)=C_i m .
$$
We can use the uniform lattice law on $XJ'$ at cost $O_J(1/X)$
with a constant depending also on $D$. The size parameter in P
is $H$. Use even dates $t$, scaled time $\gamma t/H$, and
the anchors
$$
 A_i(t,j)=\lfloor 3^j2^{-\gamma t} C_i m\rfloor .
$$
Particle $i$ enters at $t_i=2(L-k_i)$ with $j=0$, at scaled
time $1-s_i/M+O(1/H)$. Its anchor agrees with the desired
floor except within $C_i r^{k_i-L}$ of a floor boundary.
The fractional part of $C_i U'r^{k_i}$ has bounded density,
so this costs $o(1)$. No observations before $t_i$ are needed
for this particle.

### Individual intervals

We spell out the parameters for steps 2 through 7 of P,
`lem_sample_to_brownian`. For a cell $[t,t+l)$ put
$R_0=\lceil H^{2/3}\rceil$, $q_H=\sqrt{H/\gamma}/2$ and
$$
 W_{t,l}(Q)=\lfloor 3^{t/2-R_0}2^{-t}Q(m)\rfloor\bmod 2^l .
$$
With $J_l$ counting odd departures, the cell sends $j$ to
$$
 j+J_l(3^{R_0+j} W_{t,l}(Q))-l/2
$$
for $|j|\le R_0$ and fixes it otherwise. The count uses any
positive representative modulo $2^l$. Compose the cells in
time order.

Fix $0<\delta<\min_i s_i/(4M)$. Observe from each entrance
to scaled time $1-\delta-\gamma\epsilon$, then hold the
count fixed through $1-\delta$ at date $\tau$. Round all cuts
consistently to even dates. Choose $\epsilon>0$ small as below.
Only the terminating grids of P are needed. At every observation
the time in scaled units is at least $1/3$ and the polynomial
has weight one, reduced to itself. Use P, `lem_one_interval_delay`,
with lower bound $\xi=1/3$ and single-polynomial margin
$\omega=\delta$. Divide each observed interval into a fixed
number of equal parts up to rounding. Choose the number large
and a delay $l'=c'H+O(1)$ with $c'>0$ small so that each
part and delay together fit strictly within both $\delta H/4$
and the single-polynomial length allowance in P,
`prop_sparse_polynomial_words`. Impose the same conditions on
the final hold with its delay. The observed part lengths
divided by $H$ stay bounded below for all small $\epsilon$.
The anchors for inputs $O(\sqrt H)$ have log heights at least
$\delta H-O(\sqrt H)$ at the cuts. Thus the segments used to
compare labels avoid $F$ by R, `tracks_avoiding_finite_sets`.

At the end of each observed part divide the output by $q_H$,
round to the nearest grid point $ag$, $g\in\mathbb Z$, and use
$\lfloor q_H ag\rfloor$ for the next input. Fix a tie rule and
count an exit for $|g|>P_0$, with separate mesh $a$ and cutoff
$P_0$ at each cut. From each deterministic preceding point the
increment before rounding has the centered binomial law up to
$o(1)$ in total variation by the single-polynomial comparison
and E, `lem_count_map_composition`. This holds on every fixed
subdivision. The delay lemma bounds the probability of coverage
but unequal labels at the two anchors by
$$
 O((1+a q_H)/\sqrt{l'})+o(1).
$$
For a hold the numerator becomes $1+O(\sqrt{\epsilon H})$.
The delay compares labels only. The next update begins at
the cut, so delays may overlap.

Fix a tolerance $\alpha>0$. Choose each mesh in turn small
enough that the delay errors summed over all possible preceding
points fit the allotted budget, with total below $\alpha$ and
$\sum a<\alpha\sqrt\delta$. After each mesh choose its range
large enough for the binomial tails and the corresponding
normal tails to sum to less than their allotted shares of
$\alpha$. These choices are uniform for small $\epsilon$.
Now choose $\epsilon$ so that the hold errors summed over the
last grids are below $\alpha$ and $\gamma\epsilon<\alpha^2\delta$.
These are union bounds over deterministic inputs. Conditioning
the estimates on the preceding observations would require
additional justification.

### Joint transfer

There are finitely many retained histories. In each one all
inputs to the interval tests are deterministic, of size
$O(\sqrt H)$. For terminal input $j$, replace $A_i(\tau,j)$ by
$$
 y_i(j,U')=\lfloor 2^{H-\gamma\tau}3^j C_i U'\rfloor .
$$
Use bin exponent $b_*=\delta+\gamma\epsilon/4$ with no residue
condition. On a bin of length $X^{-b_*}$ the variation inside
this floor is $O(2^{-\gamma\epsilon H/4+O(\sqrt H)})$.
Replacing $m/X$ by $U'$ changes the argument by still less.
Each fractional part has bounded density since the slope
grows. Thus the union of bins meeting a discontinuity for
any of the finitely many terminal tests has vanishing mass.
Changing the bin of $m/X$ to that of $U'$ also costs
$O(X^{b_*-1})$. Hence the product of terminal tests is a bin
weight up to $o(1)$ in first mean.

Apply P, `prop_transfer_composed_maps`, to the product of all
transition indicators and this weight. The last observation
has scaled time $1-\delta-\gamma\epsilon+O(1/H)$, giving
`polynomial_samples_margin` with $\xi=1/3$,
$\omega=\gamma\epsilon$ since $b_*+3\omega/4=\delta+\gamma\epsilon$.
The whole intervals satisfy the separate single-polynomial
bound above. The smaller joint length allowance is used in
that proposition only for sparse selections in the expansion
of the tests. Overlaps and different initial dates are allowed.
One fixed refinement gives total upper limiting error below
$\alpha$ across all retained histories.

In the comparison experiment each refined cell has one fresh
fair word $W$, independent of $U'$. The transfer proposition
accounts for the bounded carries in taking floors of linear
forms. All active rows in the comparison cell use
$C_i W\bmod 2^l$ from this **same** word. By R,
`tracks_coalescing_rows` and `tracks_coalescing_rows_supplements`,
the count positions divided by $q_H$ converge over that cell
to standard Brownian motions run for the limiting scaled
duration $\gamma l/H$, coalescing for ratios in $3^{\mathbb Z}$.
Our rows are odd and prime to three, so this means precisely
equal $C_i$. Different groups are independent in the limit.
The result applies along converging scaled inputs, including
ties. Append a zero coordinate at each entrance and round a
particle only at its own cuts. Each rounding follows a positive
duration since that particle's last rounding or entrance.
Conditional on its starting position for this duration its
marginal is normal, so boundaries have probability zero.
Iteration therefore gives convergence of the probabilities
of the finitely many retained histories. This use of weak
convergence concerns just those probabilities. The terminal
test for a fixed history is still evaluated with the original
$H$ and independent $U'$.

### Remove the rounding and average the terminal tests

Extend the Brownian grids beyond their cutoffs, paying the
exit bound. Couple rounded and unrounded motions by running
the union of the lists as one coalescing system within each
group, with fresh motions after a cut given the positions.
Insert both copies together. By consistency each list has
its own law. Order and the martingale property preserve the
conditional mean absolute separation of the copies while
both move. Each rounding adds at most its mesh and holding
one copy at the end costs at most $\sqrt{\gamma\epsilon}$
in mean distance. Hence each position at $1-\delta$ changes
by at most $\alpha\sqrt\delta+\sqrt{\gamma\epsilon}$ in first
mean. The unrounded exponent is the floor of $q_H$ times
the position.

For scaled positions in any fixed compact set, P,
`polynomial_samples_modulus`, or R, `tracks_row_shifts` (1),
bounds the mean change in a terminal test for exponents $j,j'$
by
$$
 O\bigl((1+|j-j'|)/\sqrt{\delta H}\bigr).
$$
Indeed both heights exceed $\delta H/2$ for large $H$, and
$C_i U'$ is uniform on a fixed bounded interval. Positions
are tight by the normal marginals and the mean distance
bound. Truncate at arbitrarily large fixed radii and then
use the estimate, whose constant is independent of the radii.
The resulting error is $O(\alpha)+o(1)$ by the choice of
$\epsilon$. At fixed $\delta$ we may send $H$ to infinity
before decreasing $\alpha$.

Take $0<h<\min_i s_i/(4M)$ and $\delta<h/2$. Stop at scaled
time $1-h$. The chance of any new merger by time one is
$O_{\rm list}(hM/\min_i s_i)$. In fact, after the later
entrance, condition on the distance $z$ of a pair. The chance
of a meeting within duration $u$ is
$2\Pr\{\mathcal N(0,1)\ge z/\sqrt{2u}\}$ by reflection,
with derivative bounded by $C/u$ uniformly in $z$. At the
stop each pair has had duration at least $\min_i s_i/(2M)$.
Sum over pairs within groups. Thus at this cost we may run
independent normal increments per stopped block through
$1-\delta$, with no further merging. This compares the two
experiments by coupling up to the first new merger. There
is no conditioning on absence of mergers.

Within each stopped block the terminal arguments coincide.
Intersect its label tests to obtain a single mark. If the
stopped position is $x$, the terminal exponent has law
$\lfloor\sqrt H Z\rfloor$ with $Z$ normal of mean
$x/(2\sqrt\gamma)$ and variance $(h-\delta)/(4\gamma)$.
Replace the variance by $h/(4\gamma)$ at a cost tending to
zero in total variation as $\delta\downarrow0$ by convergence
of the normal densities in first norm. By R,
`tracks_normal_averages`, the conditional test averaged over
this increment tends in $L^2(J')$ to its natural probability,
as $H\to\infty$ then $\delta\downarrow0$. Its base height is
$H-\gamma\tau$ with ratio to $H$ tending to $\delta$, and
the real argument ranges over $C_i J'$. The estimate is
uniform for stopped positions in compact sets, enough by
tightness. By telescoping the bounded product it holds in
first mean for all the block averages evaluated at the
common $U'$, with limit the product of their natural
probabilities. There are finitely many possible partitions.

Finally send $h$ to zero using the merger estimate. Brownian
scaling multiplies the remaining times $s_i/M$ by $M$ and
positions by $\sqrt M$ without changing the partition.
This proves the asserted finite law for label tests. Marginal
convergence on the countable label set allows restriction to
a finite set carrying arbitrarily large mass at every coordinate.
On that finite product point probabilities suffice for total
variation convergence. Passing to marks contracts the distance.

## Whole profiles

For two ages $0<s\le t$ in one group the meeting probability is
$$
 P(s,t)=\frac{2}{\pi}\arcsin\sqrt{\frac{2s}{s+t}}.             \tag{2}
$$
The distance at age $s$ is distributed as
$\sqrt{t-s}|Z_1|$, and by reflection the pair merges by age
zero with probability $\Pr\{\sqrt{t-s}|Z_1|\le\sqrt{2s}|Z_2|\}$
for independent standard normals $Z_1,Z_2$. Uniform angle gives
(2), including the tie. In particular
$1-P(s,t)\ll\sqrt{(t-s)/s}$.

In one group construct the paths for the countable set of
positive dyadic ages through one by consistency of finite
lists and countable probability extension. Consistency follows
from R, `tracks_coalescing_rows_supplements`, applied between
successive entrances. Enumerate the ages and give each final
block the index of its first member. For $0<t\le1$ take
$t_n=2^{-n}\lceil 2^n t\rceil$. The indices for $t_n$ stabilize
almost surely for fixed $t$ by the summable bound on successive
nonmeetings in (2). Let $I(t)$ be the eventual index, using the
first block if there is none. This version is jointly measurable
as a limit with a measurable failure set. For any fixed finite
list of additional ages, include them in the construction.
The same summable estimate compares each to its approximants,
so their partition agrees almost surely with that read from
$I$. Give the blocks independent labels with law $\nu$,
independent of the paths. Thus the label profile $Z(t)$
read at $I(t)$ has the required finite laws. Use independent
copies in different groups.

For measurable label profiles modulo null sets use the metric
$$
 d_0(g,h)=\int_0^1 {\bf1}_{g(t)\ne h(t)}\,dt .
$$
It is separable by finite step functions with rational cuts,
using truncation and approximation of measurable sets by
finite interval unions. It is complete since a subsequence
with summable successive distances stabilizes pointwise almost
everywhere. The random profile is measurable in this space,
as distances to the countable dense family are measurable
by integration. Applying a bounded function of the labels
is Lipschitz to $L^1$ with constant twice its supremum norm.

Approximate each profile by its values at $t_n$ on the
dyadic mesh. For fixed $n$ the finite law proves convergence
for these step profiles. For a fixed $t$ the limiting chance
of a label mismatch between $t$ and $t_n$ is
$$
 \left(1-\sum_\lambda\nu(\{\lambda\})^2\right)(1-P(t,t_n)).
$$
This is also the error probability in the limit process.
By bounded convergence in $t$ it gives vanishing expected
$d_0$ error as $N\to\infty$ then $n\to\infty$. Hence bounded
Lipschitz tests converge on each finite product, proving weak
convergence there. This also gives joint convergence on the
countable product, since a metric with weights $2^{-j}$ on
the enumerated coordinates has uniformly negligible tail.
Apply the mark function to obtain (a).

## Support of the profile

For each $\eta>0$ the dyadic particles of ages at least $\eta$
occupy only finitely many final blocks almost surely. To see
this take a finite list and adjoin two paths from $-R_*,R_*$
at age one. With probability tending to one as $R_*\to\infty$
they stay respectively in $[-2R_*,-R_*/2]$ and $[R_*/2,2R_*]$
down to age $\eta/2$, by reflection. On this event order
places the particles in $[-2R_*,2R_*]$ at that age. Conditional
on the history so far, sort their positions. The expected
number of distinct descendants is at most
$1+C R_*/\sqrt\eta$ on the event, by summing the reflection
bound $Cz/\sqrt\eta$ for separation of neighbors with gap $z$.
This gives tightness uniformly over finite lists by first
choosing $R_*$ and then a large count threshold. Counts on
increasing lists are nondecreasing, which proves finiteness.

Let a finite step function take any labels of positive $\nu$
mass. Remove disjoint small neighborhoods of its interior cuts
and of zero, of arbitrarily small total length. In each gap
at a cut arrange for two auxiliary paths, started at age one,
to change sign. Both must be negative for all retained older
ages, positive for all retained younger ages down to zero.
All auxiliary paths must stay strictly ordered through age
zero. This event has positive probability. Indeed, choose
distinct negative initial levels and positive final levels
in the same order, moving the rightmost pair first, then
the pair to its left, and so on in order of decreasing cut
age. Interpolate linearly in the corresponding gaps and
stay constant elsewhere. Small uniform tubes around these
paths are disjoint. Independent Brownian paths have positive
probability of staying in the tubes. Take a sufficiently
fine subdivision containing the bends. The endpoint
conditions have positive probability by the Gaussian
increment densities. Conditional on them the independent
bridges have positive probability of uniformly small
fluctuations, since a bridge on a short interval has the
law of Brownian motion minus its linear endpoint interpolation
and the supremum of the motion is small with high probability
by reflection. In the tubes the auxiliary paths never meet,
and adjoining the dyadic particles leaves their law unchanged.

By order no block of dyadic starts in one retained interval
can occur in another. Indeed, the older starts remain to
the right of both separating paths and younger starts to
their left. There are only finitely many such blocks.
Conditionally on the paths, giving them the prescribed
labels has positive probability. Almost every age of each
retained interval then has the required label, by dyadic
approximation and Fubini. Thus every $d_0$ ball about the
step function has positive probability. By density this
holds for every measurable profile with values almost
everywhere among the positive-mass labels. The analogous
$L^1$ assertion for marks holds for values in $S$ since
the positive-mass values are dense in $S$. Independence
gives the product assertion for any finite choice of groups.

## The occupation law

The integral is continuous on $L^1$, proving convergence of
the averages. All marks are bounded. Sampling $q$ independent
uniform ages and integrating the product gives the $q$th
moment. For a binary mark the conditional product mean is
$p^{K_q}$. For general marks the one-age mean is $p$, and
the covariance at ages $s\le t$ is $V P(s,t)$. The average
of (2) on the unit square is
$$
 \int_0^1P(x,1)\,dx
 =1-\frac{2\sqrt2}{\pi}\int_0^{\pi/2}
                   \frac{\sin^2 u}{1+\sin^2 u}\,du
 =2-\sqrt2 .
$$
Use $x=s/t$ on the lower triangle, integrate by parts, and set
$x=\sin^2 u$. The remaining integral of $1/(1+\sin^2 u)$ is
$\pi/(2\sqrt2)$ by the tangent substitution. This gives the
variance.

### No atoms when $V>0$

Let $w_j$ be the length of $\{t:I(t)=j\}$. They sum to one
and infinitely many are positive almost surely. For the latter
claim take one independent uniform age in each interval
$[2^{-i^2-1},2^{-i^2}]$, $i\ge1$, independently of the paths.
No such age selects a zero-weight index almost surely by
conditioning on the paths. For $i<j$ the chance that the two
indices agree is at most $C2^{-(j^2-i^2)/2}$ by (2). The sum
over all pairs converges, so only finitely many pairs agree
almost surely.

Conditionally on the partition,
$B=\sum_j w_j \xi_j$ for independent $\xi_j$ of law $\mu$.
This law is concentrated on countably many atoms, with at least
two distinct ones when $V>0$. Fix two of these. Reveal which
positive-weight indices have either value, and all other
values. Infinitely many choices remain almost surely by
independence. Each is independently the larger value with
a fixed probability $\rho\in(0,1)$. Reveal all but the first
$m$ such choices. For a prescribed sum, the subsets of these
$m$ indices with the larger value form an antichain, because
all weights are positive. A uniformly ordered maximal chain
meets it at most once, so if $a_j$ subsets have size $j$ then
$\sum_j a_j/\binom mj\le1$. Its probability is at most the
largest mass of a binomial variable with parameters $m,\rho$,
which tends to zero by Stirling's formula. The bound is
uniform in the revealed values. Hence $B$ has no atoms.

### Equivalence to length

Write $A(t)=t^{-1}\int_0^t Y(u)\,du$. By Brownian scaling
$A(t)$ has the law of $B$ for each fixed $t>0$. Indeed all
moments agree by sampling finitely many uniform ages scaled
by $t$, and polynomial approximation determines a bounded
law. Thus $A(t)$ almost surely avoids every value in the
countable range of the mark at each fixed $t$. By Fubini and
differentiation of the integral, almost surely
$$
 A'(t)=(Y(t)-A(t))/t\ne0\quad\text{for almost every }t.
$$
Such a path pulls back null sets to null sets. Cover the
nonzero derivative points by the countably many sets on which
$|A(t)-A(s)|\ge |t-s|/m$ whenever $0<|t-s|<1/n$, for positive
integers $m,n$. Split each set into pieces of diameter less
than $1/n$. On each piece the inverse on its image is
Lipschitz. Lipschitz maps preserve null sets by interval
covers, giving the assertion. Integrating over $t$ and using
the common law proves absolute continuity of $B$.

Conversely take $\min S<u<v<\max S$. Pick atoms $c<u$ and
$d>v$. Choose $0<z<1$ small so the step function equal to
$c$ up to $z$ and $d$ thereafter has mean greater than $v$.
By profile support, with probability $\beta>0$ we have
$A(z)<u$ and $A(1)>v$, since these are open conditions.
On $[z,1]$ the function $A$ is Lipschitz with constant
$K=2\|f\|_\infty/z$. For every Borel set $E\subset[u,v]$,
on that event the inverse image in $[z,1]$ has length at
least $|E|/K$ by continuity and the Lipschitz bound. Thus
$$
 (1-z)\Pr\{B\in E\}
 =\mathbb E\int_z^1 {\bf1}_{A(t)\in E}\,dt
 \ge\beta |E|/K .
$$
Since $B$ lies in $[\min S,\max S]$, exhaustion by compact
interior intervals proves (b).

## One multiplier and selected indices

First use all successive exponents through each length in
any fixed unbounded set of lengths. For a fixed label cutoff
take a finite set of rows $(c,d)$ and one step target per
group, using positive-mass labels and rational cuts. Require
each row to be within a given positive rational $d_0$ radius
of its target. The limiting probability of the open condition
in the Brownian experiment is positive by support. Almost
every $U$ meets it infinitely often. Otherwise restrict
Lebesgue measure to a bounded subset of positive measure
of the failures and normalize. With this absolutely continuous
law the probabilities tend to zero along the set of lengths
by bounded convergence. Part (a) for labels gives a strictly
positive lower limit by weak convergence on open sets, a
contradiction. Take the countable intersection over all such
requests and all $B_0$. Approximation and diagonal choice now
allow any positive-mass label profiles, including step
targets with real cuts, jointly on any finite set of rows.

For the schedule of (c) choose an integer $D_*>0$ and an
increasing deterministic sequence of lengths $N$ in
$\mathcal A$ with $k_N\le D_*N$. Pass to a further sequence
so that
$$
 b(t)=\lim_N k_{\lceil Nt\rceil}/(D_*N)
$$
exists at all rational cuts $0<t\le1$, and put $b(0)=0$.
As $k_i$ is strictly increasing,
$b(t)-b(s)\ge(t-s)/D_*$ for rational $s<t$. Apply the previous
paragraph to the unselected lengths $D_*N$ on this sequence.
Given a finite step request on the selected terms with
rational cuts, move each cut $t$ to $b(t)$ in the unselected
profile and extend the last piece to one. If $b(1)<1$ this
extension uses no new label. Select lengths on which the
unselected errors tend to zero. Every mismatch there costs
at most $D_*$ times as much in the selected profile. Near
a cut the selected boundary $k_{\lceil Nt\rceil}$ differs
from the intended boundary by $o(N)$ indices, so at most
$o(N)$ selected terms per cut are affected, including any
rounding. This proves simultaneous approximation of all
finite step requests on the selected terms.

The full-measure set so obtained works for all bounded marks.
After choosing the mark, approximate a desired $S$-valued
profile by finite rational-cut step functions with values
among atoms of $\mu$. Choose a positive-mass label giving
each such value, possible since $\nu$ is countable. The
label approximation suffices by the Lipschitz bound for
the mark. At step $j$ of a diagonal choice impose the first
$j$ rows in an enumeration and errors tending to zero, always
increasing $N$. This gives a single subsequence for the
entire target family.

For necessity, (1) gives expected fraction of unequal labels
on any two rows in the same group at most
$$
 O\left(N^{-1}\sum_{i\le N} k_i^{-1/2}\right)=O(N^{-1/2})
$$
on every fixed compact multiplier interval away from zero,
by the common-denominator reduction. The bound is summable
on dyadic lengths. Hence almost surely the fraction tends
to zero there, and then at every length by monotonicity
of the numerator. Intersect over countably many rows,
cutoffs, and intervals covering the positive axis. This
forces within-group equality for all joint limits.

Finally G, `lem_zero_variance_marks`, gives positive natural
mass to the label at every $y>B_0$ prime to three. Apply it
to the corresponding label indicator. Above $B_0$ all sites
have such labels except possibly $2^i u$ with odd $u\le B_0$
divisible by three. Through height $X$ there are only
$O_{B_0}(1+\log X)$ exceptional sites including small ones.
For each fixed row on the same compact intervals the chance
of one at exponent $k$ is $O((1+k)r^{-k})$ for large $k$,
summable even before selection. Thus almost surely every row
eventually has only positive-mass labels, simultaneously for
all cutoffs. Mark profiles therefore have vanishing integrated
distance from $S$. Closedness of $S$ forces the asserted
membership for every $L^1$ limit.

## Why the schedule is fixed

Use lengths $N=4^j$, $j\ge1$, and prescribe zero then one at
the midpoint of the row $c=1,d=0$. For any binary sequence
begin with $k_1=1$. At each such $N$ the choices through
$N/4$ end at most at $N/2$. For $N/4<i\le N$ consider two
continuations, $k_i=i+N/4$ and $k_i=2i$. Both preserve strict
increase and $k_i\le2i$. Every even sequence position in
$(3N/4,N]$ needs a one in the first continuation and a zero
in the second. Thus one continuation has at least $N/16$
errors. Choose it and repeat. No subsequence of these lengths
can realize the target. When $V>0$ both binary values belong
to $S$, proving the last assertion of (c).

## Examples

For the examples, visiting one and missing one are invariant
and a nonempty one of these sets has positive density by
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]].
For visits to five use `mark_five_mean` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
Only the step from five itself breaks the mark identity.
