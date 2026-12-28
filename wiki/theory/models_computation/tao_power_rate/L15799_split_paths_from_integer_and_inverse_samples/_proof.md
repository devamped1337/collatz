---
name: theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/_proof
desc: |
  Compare the whole integer prefix with a weighted pair.
  On inverse words first sample a uniform terminal rank,
  then move it to one using the atom of counted agreement.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/_index|L15799]].
Equations (1) to (4) are on the statement page. All
fair probabilities below refer to independent uniform
binary digits. The order of the two starts will sometimes
be fixed before imposing an event.

## 1. Fair words and the two classes

A row $3^a u+I$, $I\in\mathbb Z[1/3]$, starts with count
$a$. Agreement in both site and adjusted count persists.
Call failure of this agreement through a given date
survival. A word of length $l$ sends $x$ to
$3^J2^{-l}x+U$, with $J$ its odd count and $U$ its
nonnegative real offset. On fair words $\mathbb E U=l/4$
by the affine recursion. Each row separately has fair
bits of parity, even after any restart with a fresh
uniform binary variable. Indeed a parity word specifies
one class modulo $2^l$ by successive inversion. On that
class the terminal site is an affine function of the
remaining argument with slope a power of three, hence
again uniform in the binary integers.

At a restart use any row's site as variable. The new
degree of another row relative to it is the difference
of adjusted counts. If their initial relation was
$x'=3^d x+I$, their new intercept is
$$
           3^{J'}2^{-l}I+U'-3^{d+J'-J}U.                    \tag{5}
$$
It lies in $\mathbb Z[1/3]$ since it has only possible
denominator primes two and three and is integral at two.
If $I$ is integral and the new degree nonnegative, it
is integral. The ordered intercept is also integral
for any two rows started with nonnegative degrees and
integral offsets in a common variable. Their expressions
in the original variable have only binary denominators,
also after inserting a neighbor or a positive power.
Eliminating the lower degree row uses only a nonnegative
power of three.

Write $\mu$ for the split measure of
[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|L15796]].
It gives two classes with indicators $p_g$ for the upper
one, indexed by affine rows $g$. With $e$ the identity,
$s(u)=u+1$ and $S(u)=3u$, write
$$
 E_i=\{p_e=i\},\qquad b=\sum_{k\in\mathbb Z}
             (p_{S^k}-{\bf1}_{k\ge0}).
$$
We use the section $b=0$ of mass one. Its images by
$S^r$ have coordinate $b=r$ and the same measure.
Each profile agrees with the step outside finitely
many indices almost surely. Under a specified prefix
of length $l$, integration in the terminal identity
site uses $2^{-l}\mu$ by the inverse branch similarities.
Rows are then read by their remaining affine maps.
In particular the class at insertion of a probe is
read at its terminal map, because all adjusted counts
change by the same reference count on restarting.

For $u,u+1$ let $D_l=J_l(u+1)-J_l(u)$, $W_l$ their
remaining distance at $l$. The law
$$
              \nu=L^{-1}{\bf1}_{p_e\ne p_s}\mu
$$
has prefix density $W_l/L$ relative to fair bits.
Each orientation has mass $L/2$ before normalization,
and $W_l\ge |D_l|$. By the fair sign estimate of
[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_index|L15797]],
$$
 \Pr(\pm D_l>0)\sim\frac{L}{\sqrt{\pi l}},
 \qquad |D_l|/\sqrt l\mid\{\pm D_l>0\}
      \ \Longrightarrow\ 2x e^{-x^2}\,dx\quad(x>0).
$$
This includes convergence of first moments. Since
$\mathbb E W_l=L$ and $\mathbb E|D_l|\to L$, we have
$$
 \lim_{A\to\infty}\limsup_{l\to\infty}
     \mathbb E[W_l{\bf1}_{W_l>A\sqrt l}]=0.                  \tag{6}
$$
For instance on $W_l>2A\sqrt l$ bound $W_l$ by twice
the excess $W_l-|D_l|$ plus
$2|D_l|{\bf1}_{|D_l|>A\sqrt l}$.

Use [[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_index|L15798]]
on either orientation. For the reverse order translate
by one and use the shift $-1$ as the second row.
Take the functions $\mathbf1_{p_e\ne p_s}$ restricted
to $E_0,E_1$, respectively. Both integrals are $L/2$,
so the two occupation sums converge after scaling to
$2L R_-,2L R_+$. The scaled difference between the
middle and lower paths is read by $-b/\sqrt N$ at
the current lower site. The original order by eventual
classes agrees with the order by count at $N$ with
probability tending to one, since the limiting gap
is strictly positive at time one.

At a fixed positive scaled time the number of powers
$1\le k\le D_i$ in the lower class at the lower site,
divided by $\sqrt N$, has the same limit as this gap
reading, jointly with the other paths. In fact we may
replace $p_{S^k}$ there by $\mathbf1_{b+k\ge0}$. For a
fixed section profile the total number of discrepancies
over any translated interval of length $\le K\sqrt N$,
divided by $\sqrt N$, tends to zero uniformly in the
translation and is bounded by $K$. The global density
estimate of L15797 at $i=\lfloor Nt\rfloor$ gives a
Gaussian majorant $C_t N^{-1/2}\exp(-c_t b^2/N)$ up
to an error tending to zero in first norm. Summing
over levels and using bounded convergence on the
section proves the replacement in probability. Remove
$K$ by tightness of the scaled gap. The normalized
step count differs by at most $1/\sqrt N$ from
$-b/\sqrt N$ clipped to $[0,(D_i)_+/\sqrt N]$, and
$0\le W-Y\le Z-Y$ in the limit. At zero the reading
vanishes. This proves (2) for the split experiment,
with class comparisons in place of marks.

## 2. The integer prefix

Fix a time window $[0,T_0]$ and restrict the power
exponents for now to $k\le K\sqrt N$. Take
$m=\lfloor\sqrt{NB}\rfloor$. Thus $N=o(m)$ and
$m=o(B)$. Read the first $m$ low bits of the integer
$x$ before ordering the rows. Their law differs from
fair bits by $O(2^{m-B})$ in total variation. Outside
a discarded interval of probability $2^{-B+O(m)}$
no original or probe trajectory can meet the fixed
defect or target set by $m$, since $Tz\ge z/2$ for
positive $z$ and insertions only increase the site.
This bound also holds conditionally on any prefix,
with a changed constant in the exponent.

At $m$ each remaining site has slope $3^a$ in the
integer quotient, where $a$ is its adjusted count.
Offsets are integral of size $2^{O(m)}$ by the
recursion. For any two rows let $W_m^{12}$ be their
remaining distance. The conditional probability of
different readings is bounded by
$$
              C W_m^{12}/\sqrt B+2^{-B+O(m)}.                \tag{7}
$$
For $0<W_m^{12}=o(\sqrt B)$ it is
$$
       (4p(1-p)\sqrt{\gamma/\pi}+o(1))W_m^{12}/\sqrt B        \tag{8}
$$
for either mark, uniformly along all such sequences.

To prove this first omit deadlines. In the lower count
variable one samples an initial interval of log height
$B+O(m)$ in one class modulo $3^{O(m)}$, up to
$2^{-B+O(m)}$ endpoint and positivity errors. The
second row is $3^d$ times that variable plus an integer
of magnitude $2^{O(m)}$, with $d$ the count gap.
For $d\le\sqrt B$ apply
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]].
Its fair distance is $W_m^{12}$, by the count drift
identity there. On nonidentical rows this is at least
one. For a mark with finitely many defects, use those
sites as the first-hit set. On paths avoiding them the
mark is constant on each meeting class of such paths.
For visits use the singleton target. Thus permanent
disagreement gives different marks with conditional
probability $2p(1-p)+o(1)$, and earlier absorption
contributes $o(P)$ where
$P=\operatorname{erf}(W_m^{12}\sqrt{\gamma/(B+O(m))})$,
using the actual log height. This uses the rational
Subspace Theorem for the two labels. The linearization
at zero gives (8). For $d>\sqrt B$ use $W_m^{12}\ge d$.
Identical rows give equal marks except for the discarded
early visits. By
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]],
five and 85 each have positive visitor density. Their
visitor sets are disjoint since both paths reach eight
without visiting the other, and eight goes to the
ordinary cycle.

### Keeping the deadline

We need an error $o(P)$ even when $P$ is of order
$B^{-1/2}$. Use the
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|delayed comparison in L14401, Sections 2 and 3]]
for $d\le\sqrt B$ on its retained octaves. There the
integer part $b'$ of the log height is asymptotic to
$B$. Set
$$
 l=\lfloor(b'-(b')^{.90})/\gamma\rfloor,\qquad
 r=\lfloor(b')^{.84}\rfloor .
$$
Hits through $l+r$ after the prefix cost
$O((b')^{-.52})=o(P)$. With no earlier hit, agreement
in both site and count there precludes either type of
disagreement because the two remaining deadlines are
identical. For all other rows test survival there times
the indicator that some row visits five in its future
but only after the deadline. This bounded test depends
on the compared sites and counts and their continuations.
Its comparison error is $o(P)$. It vanishes if the fair
pair has merged by $l$, and the surviving prefixes
outside the good set in Section 3 cost $o(P)$.

On that set the restart at $l$ gives two log heights
$(b')^{.90}+O((b')^{.54})$. Replace the upper intercept
by an independent uniform residue as in Section 3.
The actual and replacement upper rows coalesce by a
third of the restarted lower log height, before a hit
is possible, with error $o(1)$ there. Each resulting
marginal is uniform on an octave up to negligible
endpoint error. By
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
and subtraction of initial intervals, each probability
of a finite hit later than $H-m-l$ is $o(1)$, since
$H-m-l\sim(5-1/\gamma)B$ and both log heights are
$o(B)$. This error multiplies mass $O(P)$. Summing
the octaves as in L14401 proves (7) and (8) for the
common deadline.

### Counted tests and the coupling

For the counted version, all tests through $h$ are
determined by $h$ bits. Equal adjusted counts make the
quotient slopes equal, so that site equality is decided
too. Fair replacement costs $O(2^{h-B})$, also
conditionally on an $m$-prefix. Use the fair part of
L14401 through $h-m$ more steps. The bound (7) holds
with this exponential error, and (8) becomes
$(2+o(1))W_m^{12}/\sqrt{\pi h}$, since $m=o(h)$.
For a gap larger than $\sqrt B$ the trivial bound
again suffices.

For the original pair, integrate first on
$W_m\le A\sqrt m$ using (8) or its counted version.
On the complement use (7) and (6), then let $A$ grow.
This proves (1). The same calculation with absolute
errors shows that the entire conditional $m$-prefix
has total variation distance $o(1)$ from the corresponding
prefix under $\nu$. Couple them once to agree except
with probability $o(1)$. The small initial interval
also has negligible conditional probability.

## 3. A third row in the integer comparison

We first give two uniform estimates. If $v,v+1$ must
survive for $l$ fair steps, the probability of this
event and a centered count fluctuation exceeding
$x\sqrt l$ in absolute value on any one affine row
is
$$
                 O(e^{-cx^2}/\sqrt l)\qquad(x\ge1).           \tag{9}
$$
On each block $[a,2a]$ for dyadic $a$, truncated at
$l$, pay $O(1/\sqrt a)$ to survive to $a$ by
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
Condition on that prefix. The new increments on the
chosen row are fair. The binomial maximum inequality
at threshold $c_0x\sqrt l(a/l)^{1/4}$ gives the extra
factor $O(\exp(-c x^2\sqrt{l/a}))$. Include the first
bit with $a=1$ and take $c_0$ small enough that the
thresholds sum to at most $x\sqrt l$. Summing these
bounds gives (9), also for the running maximum.

Next add a third row $3^dv+I$, where $|d|\le C\sqrt N$
and $\log(2+|I|)+q=o(N)$ with $3^qI$ integral and
$q\ge0$. On the prefix law $\nu$ of the fixed pair,
if $l/N\to\infty$ then
$$
 \Pr_\nu(\text{three distinct counted sites at }l)=o(1).       \tag{10}
$$
Here and below a counted site is the pair of site and
adjusted count. Inspect the three rows at $N$. Their
centered adjusted counts are tight on scale $\sqrt N$.
Indeed restrict to $W_N\le A\sqrt N$ using (6), and
use (9) since the weight vanishes after merger.
Require each odd count to exceed $N/3$, contract the
initial displacement by requiring the counts to be
at most $.6N$, and bound each word offset by $N^{20}$.
The omitted fair probability is $O(N^{-19})$ by
binomial tails and the mean offset. The weight is at
most $O(N)$, by (5) and the translation estimate of
L15797 for the fixed pair. On the retained prefixes
the initial denominator clears, and (5) gives integral
ordered intercepts of log size $o(N)$.

Order by adjusted count $a_1\le a_2\le a_3$ and take
$r=l-N$ fresh **fair** steps. Write $q_{ij}$ for pair
survival through those steps. Uniformly with the
scaled counts restricted to a compact set,
$$
           q_{ij}=\frac{2(a_j-a_i)}{\sqrt{\pi r}}
                       +o(\sqrt{N/r})\qquad(i<j).             \tag{11}
$$
Indeed Section 1 of the proof of L14401 bounds the
distance at gap $d'\ge0$ and integral intercept $I'$
by $d'+O(\sqrt{\ln(2+|I'|)})$. Use the relative fair
law there and $\sqrt N=o(\sqrt r)$. Coincident rows
give zero directly.

The three-way distinctness indicator is bounded by
the sum of the two adjacent disagreement indicators
minus the extreme disagreement indicator, by checking
the possible partitions. The main terms in (11)
cancel. The fixed pair must survive to $N$, costing
$O(N^{-1/2})$. Thus on retained prefixes full
distinctness costs $o(l^{-1/2})$ in fair probability.
Apply (6) at $l$ and truncate the weight at $A\sqrt l$.
The discarded prefixes at $N$ had arbitrarily small
weighted probability by consistency. This proves (10).

### Applying the two estimates

A probe merged by $m$ with either original row has
the same comparison in both coupled samples, since
the original pair has different readings in each.
We work on the common prefixes outside early visits.
Treat both possible parents before ordering.

For a power probe at $j$ with
$\eta N\le j\le T_0N$, fixed $\eta>0$, $k\le K\sqrt N$,
apply (11) immediately at insertion with $r=m-j$.
Indeed the original pair under $\nu$ has tight scaled
counts by (6) and (9), and ordered intercepts of log
size $o(N)$ by (5) and the offset bounds. The extra
power changes the log bounds by $O_K(\sqrt N)$ at
most. Ordered intercepts stay integral. The original
survival to $j$ costs $O_\eta(N^{-1/2})$ under fair
bits. Exactly the cancellation and truncation above
give probability $o(1)$ under $\nu$ of three distinct
rows at $m$, uniformly for each such test. Consequently
the expected discrepancy of the truncated power sum
on the common prefixes, divided by $\sqrt N$, tends
to zero. Tightness of $D_j/\sqrt N$ under the coupled
prefix law removes the truncation.

For a neighbor, an error also needs disagreement with
the parent in at least one sample. In either sample
its joint probability with three distinct rows at $m$
is at most a constant times
$$
 \mathbb E_{\rm fair}\!\left[
 {\bf1}_{\text{original pair survives to }j}
 {\bf1}_{\text{three distinct at }m}\,
 W_m^{\rm parent,neighbor}\right],                           \tag{12}
$$
up to exponentially small errors. For integers use
(7) for this new pair and divide by (1), retaining
only the necessary original survival to $j$. For
$\nu$ enlarge the split test to the parent and neighbor
disagreement alone on those prefixes, then divide
by $L$. In this calculation the parent site at $j$
is a fresh variable. Either original site can be used
since the affine change of variable preserves $\mu$.

Pay $O((1+j)^{-1/2})$ for the first event in (12).
Given its prefix, the parent and neighbor form the
fixed pair $v,v+1$, and the remaining original row
is the third. For $\eta N\le j\le T_0 N$, (9) and
(5) give the bounds in (10) on its degree and log
height, including denominator, except on arbitrarily
small relative mass. Here the first event has order
$1/\sqrt j$ by L14135. Without any restriction on
the third row the conditional expected weight is $L$.
On retained prefixes use (10) for $m-j$ more steps.
Thus (12) is $o_\eta(1/\sqrt j)$ in the interior.
For $j<\eta N$ just discard the triple condition.

Summing and dividing by $\sqrt N$ bounds the expected
uniform error in both neighbor paths on the given window
on the successful coupling by $O(\sqrt\eta)+o_\eta(1)$.
Send $\eta$ to zero. The count paths use identical bits
and the ordering in Section 1 succeeds with probability
tending to one. This proves (2), with a common coupling
for each finite list of middle readings.

## 4. Inverse words and terminal ranks

The forward parities of the lower inverse start are
the reversed sequence of branch choices. Each forward
word occurs once. Both starts have exact denominator
$3^{P_N^-+1}$ since each inverse odd step adds one
factor of three to a nontrivial denominator and the
endpoint $v$ has exact denominator three. Each forward
odd departure removes one such factor until integrality,
which then persists. Adding one preserves denominator.
Multiplication by $3^k$ removes up to $k$ factors,
with saturation at one.

Work first with the fair word conditional on $D_N>0$.
Assign each probe the adjusted count of Section 2
and write
$$
       K=(\text{adjusted probe count at }N)-P_N^- .
$$
For a rank $1\le r\le D_N$ call the probe upper if
$K\ge r$, lower otherwise. The parents have ranks
$0,D_N$ on this scale. Rank one as the threshold gives
exactly the terminal integrality rule, even for a probe
whose parent was already integral at insertion. The
lower site at $N$ is $v$, and the higher is integral.
It is positive when $u>0$. These rank calculations
depend only on the fair word, before imposing positivity.

### A uniform rank under a change of measure

First weight fair words by $(D_N)_+/\mathbb E(D_N)_+$
and draw $r$ uniformly among the admissible ranks.
The mean in the denominator tends to $L/2$ by Section 1.
In the product of fair prefix measure and $\mu(dw)$
on the terminal lower site $w$, consider the true event
$p_e(w)=0$, $p_{g_N}(w)=1$ for the remaining upper map
$g_N$. Also consider the strip
$$
                          -D_N\le b(w)<0 .                    \tag{13}
$$
The latter uses the whole section, without requiring
$w\in E_0$. Each level has mass one, so normalizing
(13) and putting $r=-b(w)$ gives precisely the new law.

The integral of their absolute indicator difference
is $o(1)$ by the
global intercept and section replacements in
[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_proof|the proof of L15797, (5) to (8)]].
Indeed discard merged words, where both are empty.
Replacing $g_N$ by $S^{D_N}$ costs $o(1)$ in total for
the original fixed pair. For the second replacement
the level error is $o(|D_N|)$ as $|D_N|\to\infty$,
and bounded gaps on surviving words have vanishing
mass. The total first moment is bounded. Thus couple
the two normalized experiments on their common part.
On it $r=-b(w)$ exactly. By L15798, $r/D_N$ converges
jointly to $(W(1)-Y(1))/(Z(1)-Y(1))$ since the scaled
terminal gap has strictly positive limit.

We must also compare the probes. If a probe merges
with its parent by $N$, both comparisons agree on
the common part. The original pair must survive to
$j$ and a neighbor must survive against its parent
from $j$ to $N$. The joint fair cost is at most
$$
         \frac{C}{\sqrt{(1+j)(1+N-j)}}.                       \tag{14}
$$
This follows by L14135 twice, restarting with the
parent site. For a power at $j/N\to t>0$ use just
$O_t(N^{-1/2})$ from the first event. Both bounds
gain a factor $O(e^{-cA^2})$ if $D_N>A\sqrt N$,
$A\ge1$. Split a large deviation between the two
original centered counts and the portions before and
after $j$. Use (9) on the affected portion and the
ordinary survival bound on the other one. In the
second portion the fixed pair is parent and neighbor
and (9) allows any other affine row. For powers the
second portion needs only the ordinary binomial tail.
Omit portions of length zero.

For each fixed probe with exponent at most $K_1\sqrt N$
the terminal intercept relative to $w$ has log height
including denominator $O_{K_1}(\sqrt N\ln N)$ except
with fair probability $O(N^{-10})$. To see this on
each of the two portions, require each relevant odd
count within $\sqrt N\ln N$ of half its duration,
and each offset at most $N^{20}$. The bounds follow
from the binomial tails and mean offset. In (5) the
displacement multiplier over either portion is at
most $2^{O(\sqrt N\ln N)}$ because $\gamma>0$. Degrees
change by $O_{K_1}(\sqrt N\ln N)$ and adding one or
multiplying by the selected power respects the bounds.
Only the old ternary denominator and the new negative
degree can cost denominator powers in (5). These
estimates apply separately for each $k$ before testing
$k\le D_j$.

Restrict to $0<D_N\le A\sqrt N$. Replacing the probe's
terminal affine map by $S^K$ costs
$O_{K_1}(N^{1/4}\sqrt{\ln N})$ in $\mu$-integral,
by the translation bound in L15797 and invariance
under dilation. Replacing its class by the step
$\mathbf1_{b(w)+K\ge0}$ on (13) then costs
$o_A(\sqrt N)$ uniformly in $K$, by the finite
profile argument of Section 1. This step is the
rank test. For bad height use the deterministic
level bound $N$. Above the gap cutoff integrate
the Gaussian tail following (14) to bound the
expected level cost by $O(\sqrt N e^{-c' A^2})$
times the respective survival bound.

Sum (14) over $j$ to get $O(1)$. After division by
$\sqrt N$ the expected neighbor discrepancy on the
common part vanishes on sending $A$ to infinity.
This controls every partial sum. For powers the
expected error per test is $o(1)$ uniformly through
$K_1\sqrt N$ at each fixed positive time. Truncate
as in Section 1 and use tightness to remove $K_1$.
Thus (2) holds under the weighted words with a uniform
rank, jointly with the terminal fraction.

### Removing the weight

The density of the fair word conditional on $D_N>0$
with a uniform rank, relative to the last experiment,
is
$$
       \frac{\mathbb E(D_N)_+}{D_N\Pr(D_N>0)}
                 \sim\frac{\sqrt{\pi N}}{2D_N}.
$$
On $D_N/\sqrt N$ bounded away from zero apply the
joint limit. Below the cutoff the discarded probability
under the new law vanishes with the cutoff by the
sign estimate in Section 1. The original limiting
gap density at time one in L15798 is
$4r^2 e^{-r^2}/\sqrt\pi$ on $r>0$. Thus (4) integrates
to one and gives the stated new gap density. The
change of law depends only on the outer paths.

## 5. Moving the terminal rank to one

For the limiting law with (4), conditional on the
outer paths, the terminal fraction of the middle
point is uniform. Given the point the middle path
reflects backward with a fresh Brownian driver.
Its inward pushes on $[\epsilon,t]$ equal the
increments of $R_\pm$ there. These are the reflection
and occupation conclusions of
[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_proof|L15798, Sections 4 to 6]].
One may condition on the whole outer pair by letting
$\epsilon\downarrow0$ on nested intervals ending at
one. Indeed the conditional description on any fixed
shorter interval ending at one depends only on the
outer paths there.

Use the same reverse driver for every terminal
fraction $\alpha\in[0,1]$. On each $[\epsilon,1]$
the barriers are separated. From two ordered terminal
points, the two solutions stay ordered and cannot
separate after meeting by uniqueness. Before meeting
only the smaller can receive a lower push and only
the larger an upper push. Thus the distance decreases,
and the absolute differences of corresponding pushes
over any subinterval are bounded by the initial
separation. For a uniform terminal point the two
total pushes are finite down to zero by the preceding
identification. Almost surely for the outer paths
and driver there is therefore such a point. Comparison
with it gives finite total pushes for all points.
The reflected paths tend to zero at time zero by
the barriers. The total pushes on $[0,t]$ tend to
zero as $t\downarrow0$ by finiteness, and the same
bounds give uniform continuity in the terminal point
for the path and both push functions.

Represent the discrete uniform rank as
$r=\lceil A D_N\rceil$ with $A$ independent uniform
on $(0,1)$. Since $D_N\to\infty$ in probability under
the positive sign, $A-r/D_N\to0$ there. Conditioning
also on $A\le\delta$ for fixed $0<\delta<1$ gives
the limiting mixture over $0<\alpha\le\delta$.
By continuity this mixture tends as $\delta\downarrow0$
to the claimed backward law from the lower endpoint.

### Controlling the atom at a tie

We compare the rank tests on these same words. A
change on replacing $r$ by one requires
$$
                         0<K\le\delta D_N.                    \tag{15}
$$
For a neighbor at $\eta N\le j\le(1-\eta)N$ the fair
probability of (15) is $o_\delta(1)/N$, meaning that
the limsup of $N$ times the supremum at fixed $\eta$
tends to zero with $\delta$. Both survivals in (14)
are necessary because (15) excludes both parent
ranks. Pay for survival of the original pair to
$j$ and of the new pair through
$l=\lfloor(j+N)/2\rfloor$, at cost $O_\eta(1/N)$.
By (9) applied on the two portions we can restrict
all three centered counts at $l$ divided by $\sqrt N$
to a compact set, discarding arbitrarily little on
this scale. The ordered intercepts are integral with
log size $o(N)$ outside $o(1/N)$ by the height argument
of Section 4 at date $l$.

Along any subsequence with converging scaled positions
and remaining time fraction, the last fresh bits give
coalescing Brownian motions on the remaining interval
by Section 2 of the proof of L15798. For the probe
and lower original row the probability of **exact**
counted merger by $N$ also tends to the probability
of Brownian meeting. Indeed for initial scaled distance
$a$ and remaining time fraction $s>0$ the survival
limit in L14135 is $\operatorname{erf}(a/\sqrt s)$,
also the nonmeeting probability for a difference of
variance rate $1/2$ by reflection. This includes
$a=0$, with identical rows immediate. Thus the
limiting difference has precisely the zero atom
accounted for by those mergers. Restrict $D_N/\sqrt N$
to a bounded interval by tightness. Bound (15) by
membership of the scaled difference in a closed
neighborhood of zero minus exact merger. Shrinking
the neighborhood gives zero in the limit. The
subsequence argument gives uniformity on the retained
sets. This proves the stated estimate.

At either end of the time interval the sum of (14)
is $O(\sqrt\eta+N^{-1/2})$. Dividing the sum of the
error probabilities by $\sqrt N\Pr(D_N>0)$ costs
a bounded factor. Thus all neighbor counts are
approximated uniformly in probability, first taking
$N$ large, then $\delta$ small, then $\eta$ small.
For a power at $j/N\to t\in(0,1)$ take $l=j$ and
use only survival to $j$, at cost $O_t(N^{-1/2})$.
The same argument gives a vanishing conditional error
per test uniformly through $K_1\sqrt N$. Tightness
removes the truncation. At time one, $K=k$ for the
power probe and the difference of the scaled readings
is at most $\delta D_N/\sqrt N$. At zero it vanishes.
This proves the rank-one limit for a fair word given
$D_N>0$.

## 6. Keeping the arithmetic conditions

Put $m=N-\lfloor N^{3/4}\rfloor$ and let $E$ be the
retention event of (b). By
[[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_index|L15792(c)]]
with translation one, uniformly for events $F$ of
the first $m$ forward bits,
$$
 \Pr(E\cap F)=H(v)p\Pr(F,D_m>0)+o(N^{-1/2}).
$$
Here $H(v)>0$ since the fair offset series is almost
surely finite by the law of large numbers and any
number of initial zeros scales an independent copy
by that power of one half. The sign estimate gives
(3). The events $D_m>0$ and $D_N>0$ differ on
$o(N^{-1/2})$ mass. Indeed on the first event discard
arbitrarily small scaled positive gaps using Section 1.
For the remaining gaps reversal costs a vanishing
conditional probability by the second moment of the
martingale increment through $N-m=o(N)$ steps. Both
events have the same leading probability. Thus on the
$m$-prefix the laws given $E$ and given $D_N>0$
differ by $o(1)$ in total variation.

The rank-one tests depend on the **whole** word.
We give an approximation on this prefix under the
positive sign. It then holds given $E$ as well since
the retained conditional fraction tends to $H(v)p>0$.

Freeze the outer paths at $m$ up to time one. The
error tends to zero in probability by path tightness.
At one use $M_N(1)=Y_N^-(1)$ with the same freezing.
Omit neighbor probes at $j\ge m$. For every earlier
probe compare its adjusted count at $m$ with $P_m^-$,
keeping the strict positive threshold for the difference.
Fixed middle readings in the open interval eventually
use only insertions before $m$.

On the two positive signs, a different result at
$m,N$ requires survival against the parent to $m$,
and also no exact merger with the lower row by $m$.
On the interior of the time interval repeat the
argument for (15) with the same halfway cut $l<m$.
The two scaled rank differences at $m,N$ have
difference tending to zero in probability by the
fresh path convergence. Exact merger by $m$ has
probability tending to the mass at zero of their
common limiting law by L14135, since the two remaining
time fractions have the same positive limit. Excluding
that event from a shrinking neighborhood of zero gives
$o_\eta(1/N)$ fair error per interior neighbor as
$N\to\infty$ for fixed $\eta$. For a fixed interior
power date it gives $o(N^{-1/2})$ per probe within
the truncation. For the neighbor ends through $m$
use (14) with $m-j$ in place of $N-j$. Their total
fair cost is $O(\sqrt\eta+N^{-1/2})$. The omitted
dates cost $O(\sqrt{(N-m)/N})$ by (14) itself.
Sum and normalize as in Section 5. This proves the
common prefix approximation, hence the full limit
in (b) by total variation.
