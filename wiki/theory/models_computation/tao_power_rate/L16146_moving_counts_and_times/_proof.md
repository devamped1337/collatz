---
name: theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/_proof
desc: |
  Keep the initial exponent as a count on the identity
  polynomial. Transfer delayed integer records to a common
  terminal octave, average the marks and classify exact ties
  using the marginal probability of permanent agreement.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/_proof

***

Use the notation of the [statement](_index.md). In the proof,
S denotes `paper/parts/p02_two_starts/several_tracks.tex`. We use
its propositions at their stated scope. Write
$$
 R_G(x)=(T^t x,t,J_t(x))
$$
at first entry $t$ in a fixed finite set $G$, or the component and
two missing values on avoidance. A translation $[a,b]$ of a record
adds $a,b$ to the two clocks, preserving missing values. The label
is the first coordinate.

## 1. Truncating the first site

The tilted minimum exists since $T^t x\ge1$. Its time is the
first visit to $D$. Indeed the minimizing site is in $D$, and a
previous visit there would have had at most its tilted value.
For some absolute $\eta>0$,
$$
                         \#\{y\le X:y\in D\}\ll X^{1-\eta}.       \tag{2}
$$
To see this, take $n=\lfloor(\log_2 X)/4\rfloor$ and fix
$1/2<q<(1-1/16)/\theta$. For $y\ge\sqrt X$ with $J_n(y)\le qn$,
$$
 T^n y\le 2^{-(1-\theta q)n}y+2^n<2^{-n/16}y
$$
for large $X$, since the additive offset is built by the updates
$u\mapsto(3^e u+e)/2$ with $e=0,1$ starting from zero. The other
words have exponentially small fraction by the binomial bound.
Indeed one new low bit toggles the next parity at fixed earlier
bits by the odd slope on the unread quotient. This gives every
parity word once on each full period of $2^n$ sites, and one
incomplete period is harmless.

By L14130, $\Lambda$ is tight on growing initial intervals.
For $G_R=F\cup\{y\in D:y\le R\}$ the first site in $G_R$ agrees
with $W$ at the same date unless $\Lambda>R$. The law of each
finite label converges in total variation by L14130, with the
miss mass split over components as follows. Each component
has mass given by the limiting probability of $\Lambda$ in it.
Subtract the masses of the first sites in $G_R$ in that component.
These remaining probabilities sum to the limiting miss mass.
Thus the full label laws converge on their countable space.
Truncation gives the asserted probability $\mu$ for $W$ and
the same law on real octaves by subtracting endpoint estimates.
If $u$ is the time of $W$, then $h=u+h(W)$ and
$t_F=u+t_F(W)$ when finite. The first identity follows from
the first visit description. The second follows by avoidance
before $u$. This proves the assertions on the label, including
the residual count increments by iterating from $W$.

For each $Y_i$, the chance of seeing $D\cup F$ by $s=\lfloor cB\rfloor$
is exponentially small for sufficiently small fixed $c>0$. The
sites are bounded by $2^{B+s+o(B)}$. At a given date there are at
most $2^s$ inverse images per site, and the initial affine map is
injective. Thus (2) bounds the probability by
$$
               O((s+1)2^{-\eta B+(2-\eta)s+o(B)}).               \tag{3}
$$
This also holds with zero intercept. The low $s$ bits of $v$ are
uniform up to total variation $O(2^{s-B})$. For fixed intercept
and initial count difference $d$, agreement of a pair
$x,3^d x+I$ at $s$ depends only on these bits of $x$. Once the
counts agree the slopes on the unread quotient are identical.
Thus L14135 applies with the indicated error, including after
an odd multiplication. Taking $d=0$ removes each $I_i$ with
failure probability $O(\sqrt{(1+\ln(2+|I_i|))/B})+o(1)=o(1)$.
On success outside (3) all the records, adjusted counts and
permanent relations are unchanged. Work henceforth with $I_i=0$.

## 2. An integer record comparison

For $0<\delta<1/4$ take $t$ even with
$\gamma t=(1-\delta)B+O(1)$ and put $H=B-\gamma t$. Let $Z_i$ be
coalescing standard Brownian motions started at $z_i$ and take
an independent real $u$ uniform from one to two. Put
$$
 l_i=\lfloor M Z_i(1-\delta)\rfloor,\qquad
 V_i=\lfloor2^H 3^{l_i}u\rfloor .
$$
Outside positive argument ranges assign any fixed record. Their
probability vanishes for fixed $\delta$. For each fixed finite $G$
we prove the total variation comparison
$$
 \lim_{\delta\downarrow0}\limsup_{B\to\infty}
 d_{\rm TV}\left(
 \mathcal L\big((R_G(3^{j_i}v)[0,j_i])_i\big),
 \mathcal L\big((R_G(V_i)[t,t/2+l_i])_i\big)
 \right)=0.                                                       \tag{4}
$$
In particular (4) compares entire integer records, including ties.

Here are the precise inputs from
[[theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/transfer|the word estimates of L15497]].
Use one variable, degree and weight one, $X=2^B$, modulus one,
and only $Q(v)=v$ on the normalized octave. The buffer in that
input is $R_0=\lceil B^{2/3}\rceil$ since no prefix is forced by
the modulus. We supply deterministic count inputs $j=O(\sqrt B)$
to its maps. They all obey $|j|\le R_0/8$ eventually. The
positive leading form on this box is the identity with derivative
one. No multiplier varies in a polynomial or in a word estimate.

At an even date $a$ use the anchor
$A(a,j)=\lfloor3^{a/2+j}2^{-a}v\rfloor$. On an even cell of
length $d$ use the map
$$
 j\longmapsto j+J_d(3^{R_0+j}W_{a,d})-d/2,\qquad
 W_{a,d}=\lfloor3^{a/2-R_0}2^{-a}v\rfloor\bmod 2^d
$$
with the identity convention outside $|j|\le R_0$. Counts depend
only on the word, using any positive lift. The following two
conclusions are Sections 2 and 4 there.

* For fixed $\xi>0$ start at $\gamma a\ge\xi B-O(1)$ and
  $\gamma a\le(1-\delta)B+O(1)$. Take an even interval of length
  $d$ and a delay $r$, both of fixed positive proportions of $B$ up
  to bounded rounding, with $d+r$ below $\delta B/4$ and the
  single-polynomial allowance in Section 1 there for lower margin
  $\xi$ and upper margin $\delta$. Compose over any fixed subdivision.
  Round the output to $j'$ with error at most $a_0 M+1$ on coverage.
  Apart from probability $O((1+a_0 M)/\sqrt r)+o(1)$ on coverage,
  $$
     R_G(A(a,j))
      =R_G(A(a+d,j'))[d,d/2+j'-j].                               \tag{5}
  $$
  For a hold $j'=j$, replace $a_0 M$ in this error by $\sqrt d$.
  Indeed the comparison gives equality of site and adjusted count
  after the delay on the two paths. All sites before comparison are
  above $G$ since their log heights start at least $\delta B-o(B)$
  and fall by at most one per step.
* For any fixed collection of such observation intervals, products
  of bounded unit tests of the respective composed outputs at
  deterministic inputs, times any bounded unit bin weight, transfer
  to fresh independent fair words per cell, shared across the rows.
  For any tolerance a fixed common refinement makes the limsup error
  below that tolerance. The bins of $v/X$ have width $X^{-b_0}$
  where $0\le b_0<1$. The simultaneous word condition requires each
  cell start to satisfy
  $\xi B-O(1)\le\gamma a\le(1-b_0-3\omega/4)B+O(1)$
  for fixed $\omega>0$. The small total length allowance with
  these bin parameters applies to the retained groups in the
  projection of Section 4 there. The whole individual intervals
  need only the preceding single-polynomial allowance.

The first hold begins at zero, outside the word estimate.
Take $s$ even with $\gamma s=\xi B+O(1)$ and $r=\lfloor B/8\rfloor$
for sufficiently small fixed $\xi$. For $y=3^{j_i}v$ its low
$s+r$ bits are fair up to exponentially small error. Put $p=J_s(y)$.
After the first $s$ bits the pair $T^s y,A(s,j_i)$ has slopes
$3^p,3^{s/2}$ on the unread quotient. The normalized absolute
intercept after ordering the slopes is at most $1+U_s$, where
$T^s y=3^p2^{-s}y+U_s$. Indeed the anchor rounds
$3^{s/2}2^{-s}y$ by less than one. Under fair bits
$\mathbb E U_s=s/4$ by its update and
$\mathbb E|p-s/2|\le\sqrt s/2$. The lower slope is odd. Applying
L14135 on the fresh $r$ bits and averaging gives failure
$O((1+\sqrt s)/\sqrt r)+o(1)$. The two compared paths avoid
$G$ up to their meeting by height. Their counts agree with
initial shifts $p,s/2$ there. Hence
$$
 R_G(y)[0,j_i]=R_G(A(s,j_i))[s,s/2+j_i]                           \tag{6}
$$
outside this error. This is the only entrance required.

## 3. Transferring finite histories

Fix an error tolerance $\alpha>0$. First choose $\xi$ small
enough that (6) for all rows costs less than $\alpha$ in the limit
and $\sqrt\xi<\alpha$. For each fixed small $\delta$ observe from
$s$ to the even date at scaled time $1-\delta-\gamma\epsilon$
and hold to $t$. Scaled time means $\gamma a/B$. The parameter
$\epsilon>0$ can be chosen arbitrarily small at the end.

Divide the observation into a fixed number of intervals ending
at even dates. Use equal proportions up to rounding and a fixed
delay $r=c_r B+O(1)$ after each interval, so that the first
input of Section 2 applies even at $\epsilon=0$. Reserve room
for the last hold with the same delay. Round each observed
output in units of $M$ to the nearest multiple of a mesh
$a_0>0$ from a finite symmetric range, then floor after multiplying
by $M$. Charge exit if the nearest multiple is outside the range.

Choose meshes successively. At an interval all preceding grid
values form a fixed finite list. Sum (5) over this list without
conditioning on selection and choose the mesh sufficiently small
for the allotted error. Require also that the sum of the meshes
is below $\alpha\sqrt\delta$. Then choose the range large enough
for the tails at those inputs. For the fair composition the
centered counts are sums of fair increments of size $1/2$
until any exit from the buffer, an event of probability
$O(B/R_0^2)$ by the maximal inequality. The binomial tails
therefore suffice. They transfer to the actual single interval
by the whole-run estimate in Section 1 of the word estimates,
which supplies the constituent words under the odd changes of
variables there. The Brownian tails obey the same cutoff choice
upon enlargement. These choices work for all sufficiently small
$\epsilon$ because the number of intervals and their length
bounds stay fixed. All exits and all observed delay errors
together can have limsup below $\alpha$. Finally choose
$\epsilon$ to make the last hold error, summed over the final
grid, less than $\alpha$ in limsup and
$\gamma\epsilon<\alpha^2\delta$.

Equations (5) and (6) telescope on every successful history,
even when delays overlap. At a last exponent $j$ the record is
$R_G(A(t,j))[t,t/2+j]$. Set
$b_0=\delta+\gamma\epsilon/4$ and $\omega=\gamma\epsilon$,
so $b_0+3\omega/4=\delta+\gamma\epsilon$. This gives precisely
the simultaneous margin through the observation cutoff and
$b_0<1$. At each fixed final grid point $A(t,j)$ is the floor
of $2^H3^j(v/X)$, with coefficient $X^{\delta+o(1)}$.
That argument varies by $O(X^{\delta-b_0+o(1)})$ on a bin.
The total mass of bins meeting a floor discontinuity is
$O(X^{\delta-b_0+o(1)}+X^{\delta-1+o(1)})$ by counting the
cuts and the lattice points. Replacing the bin of $v/X$ by that
of a uniform real $u$ costs $O(X^{b_0-1})$ in total variation.

For every fixed nonexit history its indicator is a product of
transition tests at deterministic inputs. Any unit test of its
terminal records is a bin weight up to the preceding errors.
Choose a common refinement in the second input of Section 2
for this finite set of histories with total limsup error below
$\alpha$. In the fair experiment use S,
`tracks_coalescing_rows`, on each cell. Its rows are all $(1)$,
its buffer is $R_0$, its word is common and its inputs divided
by $M$ are in the required scale. This gives coalescing Brownian
motion on each cell for every sequence of inputs with converging
scaled values. Consequently the transition converges also at
random inputs with a limiting law independent of the fresh word.
Indeed couple those scaled inputs to converge almost surely
and apply bounded convergence to the conditional tests. Each
rounding cut after positive time has zero limiting mass by the
normal marginals. Induction through the fixed subdivision gives
convergence of all finite history probabilities. In this use of
the fair experiment every row follows its actual rounded input,
so no independence of overlapping tests is needed. The terminal
test integral at each history can still vary with $B$, since
the sum of the absolute errors in the probabilities tends to
zero. This proves the comparison to motions with the indicated
holds and grids, uniformly over tests of the integer records.

For the removal of grids, let $j'\ge j$ with $j,j'=O(\sqrt B)$.
The records from the two terminal floors with their respective
shifts disagree under the common real $u$ with probability
$$
                \ll \frac{1+j'-j}{\sqrt{\delta B}}+o(1).           \tag{7}
$$
In fact the integer and fractional parts of $2^H3^ju$ are
independent uniform parts up to the two incomplete unit intervals,
of relative mass $O(2^{-\delta B/2})$. Conditional on the
fraction $w$ the larger integer is $3^{j'-j}$ times the smaller
plus $\lfloor3^{j'-j}w\rfloor$. L14135 at
$\lfloor\delta B/4\rfloor$ steps applies with an exponentially
small low-bit error. Both paths stay above $G$ this long.
The difference of the count shifts is exactly $j'-j$, giving
(7). The implied constant is absolute on each fixed compact range
of the scaled inputs for all sufficiently large $B$.

Couple rounded motions with unrounded copies by running a single
coalescing system for both lists between cuts and restarting
from all current positions at each cut. Consistency under deletion
gives the required laws. The mean absolute gap in a pair moving
together in this system stays constant by order and the martingale
property. A round increases the mean gap by at most the mesh and
a hold of duration $a$ by at most $\sqrt a$. For the estimate use
unbounded grids after charging exits. Keep the entrance hold for
now. At the terminal date the expected integer discrepancy is
at most $1+M(\alpha\sqrt\delta+\sqrt{\gamma\epsilon})$.
Restricting the positions to a large compact set at arbitrarily
small cost, (7) gives a total error $O(\alpha)+o(1)$.
To remove the entrance hold, the mean discrepancy at time $\xi$
is at most $\sqrt\xi$ per row, starting both versions at $z_i$.
Through a common time interval of length at least $1/2$, a pair
with gap $d$ fails to meet with probability at most $C d$ by
the reflection principle for variance two. On meeting the terminal
positions coincide. This costs $O(\alpha)$ uniformly for small
$\delta$. Constants after summing may depend on the fixed list.
The tolerance was arbitrary, proving (4).

## 4. Endpoint times and labels

On bounded Brownian positions, $V_i$ has conditionally the
uniform octave law at height $w_i=H+\theta l_i$ up to negligible
endpoint error. In particular $w_i/B\to\delta$ at fixed
$\delta$. By L14131, on the submeasure of finite hits of $G$,
its residual time is $w_i/\gamma+O_{\Pr}(\sqrt{w_i})$.
This uses the single-start estimate at both ends of the octave,
uniformly as its height grows. Restoring the clock shift gives
$$
 \frac{t+t_G(V_i)-B/\gamma}{\sigma_B}
      =Z_i(1-\delta)+O_{\Pr}(\sqrt\delta)+o(1).                   \tag{8}
$$
Here the tightness constants work in the successive limits since
for fixed compact ranges $w_i\le2\delta B$ eventually. Normal
tails remove the compact restriction. This only uses marginal
laws and a finite union bound.

The probability that a pair merges between $1-a$ and $1$ is
$O(a)$ uniformly in its starting gap for $0<a<1/4$. Differentiate
the nonmeeting probability $\operatorname{erf}(d/(2\sqrt s))$
in $s\ge3/4$. Thus the partition by endpoints at $1-\delta$
may be read at time one with vanishing cost. On a block at
$1-\delta$ the terminal integer and both shifts are identical.
For a pair in distinct blocks at one, the probability that their
endpoint gap is positive but below $\rho$ tends to zero as
$\rho\downarrow0$. Hence by (8) a tie of the shifted finite dates
between these blocks has vanishing probability. This proves
the partition assertion on finite hits of $G$ in the comparison
experiment, with equality of the entire shifted triples there.

For completeness we evaluate the labels jointly with (8).
Work with bounded Lipschitz tests of the times and fixed label
indicators. Stop the motions at $1-a$, $0<2\delta<a<1/4$.
Replace the endpoint positions for time tests by the stopped
positions, at expected cost $O(\sqrt a)$ after (8). Keep one
representative per stopped block and continue those independently
to $1-\delta$ for the terminal labels. By the merger estimate
this changes the law by $O(a)$. Conditional on the stopped
positions, each exponent has form $\lfloor z\sqrt B\rfloor$
for a normal variable of mean $Z_i(1-a)/(2\sqrt\gamma)$ and
variance $(a-\delta)/(4\gamma)$. Replace the variance by
$a/(4\gamma)$ at total variation cost $O(\delta/a)$.

For each fixed indicator $f$ of a set of labels, a mark with
defects only at $G$, use S, `tracks_normal_averages`.
If $\psi$ is the resulting normal density, it gives
$$
 \lim_{\delta\downarrow0}\limsup_{B\to\infty}
 \left\|\int_{\mathbb R}\psi(z)
 f(\lfloor 2^H3^{\lfloor z\sqrt B\rfloor}u\rfloor)\,dz
                   -d(f)\right\|_{L^2(1,2)}=0,
$$
where $d(f)$ is the natural mean. The variance is fixed at
this step, $H/B\to\delta$, and the estimate is uniform on
compact sets of means. A product of tests on a single block
is one such indicator. Conditional on the **same** $u$, normal
increments on the different blocks are independent. Telescope
the product of these averages and use Cauchy–Schwarz in $u$.
This replaces them by independent label draws with their natural
law, independent of the stopped positions. Restricting to compact
means costs arbitrarily little by the marginals. Label tails
are likewise small by testing complements of finite sets on
each row. Let $\delta$ decrease to zero, then $a$ decrease to
zero. This proves the joint assertion for time, labels and
finite-hit ties at $G$ by (4).

## 5. From finite hits to permanence

To pass to $G_R$ of Section 1, tightness of $\Lambda(Y_i)$
is needed on the actual sample. Add an independent uniform integer
in $0,\ldots,3^{j_i}-1$ to $3^{j_i}v$. The result is uniform
on an octave at height $B+\theta j_i$ up to relative endpoint
error $O(2^{-B})$. Equations (2), (3) and L14135 remove this
shift uniformly, since its log size is $O(\sqrt B)$. L14130
on the octave therefore gives the required tightness. The same
argument works for the fixed list by a union bound.

Apply Section 4 first for fixed $R$, then let $R$ grow. On the
actual list, except for probability tending to zero in this order,
all $G_R$ hits are the first hits in $D\cup F$. On the Brownian
side the natural labels have the same approximation by Section 1.
All residual times on hits and residual odd counts to $h,t_F$
from $W$ are tight, being finite functions of a tight countable
label on their respective events. They contribute $o_{\Pr}(1)$
after scaling. Within a block identical first triples at $W$
therefore give identical triples at $h$ and at $t_F$, with a
common miss if applicable. Distinct endpoint values still give
different actual dates with high probability wherever the dates
are present. Formally, the partition by exact first times at
$W$ converges jointly to the endpoint partition by the finite
tests and truncation. Adding the same residual on a block
preserves its ties. The probability of a new tie between blocks
vanishes by the positive-gap argument following (8).

For the count clock, before either finite first hit at $h,t_F$
no site repeats. Multiplication of the step factors yields
$$
 t=\log_2 Y_i+\theta J_t(Y_i)-\log_2 T^tY_i+
    \sum_{\substack{u<t\\T^uY_i\ {\rm odd}}}
            \log_2(1+1/(3T^uY_i)).
$$
The sum is $O(\log(t+2))$ by distinctness. The hit site is
tight, $t=O_{\Pr}(B)$ on hits and
$\log_2 Y_i=B+\theta j_i+O(1)$. Substitution in (1) shows
that the two clocks differ by $o_{\Pr}(1)$ since
$1-\gamma=\theta/2$.

Finally, equality of tilted triples implies permanent agreement.
The probability of permanent agreement for a pair tends to its
Brownian tie probability by L14720(b). To apply it with zero
intercepts, replace the octave by the integers from $L$ through
$2L-1$ with $L=\lfloor2^B\rfloor$, costing $O(2^{-B})$.
Take one index per distinct scaled limit, including a dummy
zero exponent if the least limit is positive. If the least
limit is zero, a representative there can be replaced by
exponent zero. Indeed any two powers with the same limiting
position differ in exponent by $o(\sqrt B)$ and agree with
adjusted counts by $\lfloor cB\rfloor$ except with probability
$o(1)$ by L14135. The lower power is an odd multiple of $v$.
This also handles all repeated limits. Deleting any dummy
motion preserves the desired law. Thus inclusion of tilted
triples in permanent agreement has asymptotically no slack
for each pair. Taking the finite union proves both assertions.
