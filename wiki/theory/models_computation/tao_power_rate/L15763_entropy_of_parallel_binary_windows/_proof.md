---
name: theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/_proof
desc: |
  Apply the circle dichotomy after inducing on odd steps.
  Count distinguishable Haar states at three places, then
  code each new block from its digits or its parities.
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/_index|parallel window bounds]].
Write $\mathbb T=\mathbb R/\mathbb Z$. Every class in
(1) has a representative with integral finite coordinates.
Subtract the 2-adic fractional part by a dyadic rational
and the 3-adic one by a rational of denominator a power
of three. Each adjustment is integral at the other prime.
The remaining ambiguity is a diagonal integer. The real
coordinate modulo one now defines $\pi:S\to\mathbb T$.

The circle readings $\pi(6^{-l}z)$ for $l\ge0$ separate
points. If all vanish, the representative of $z$ with
real part zero has finite coordinates divisible by $6^l$
for every $l$, so both vanish. These readings are compatible
under multiplication by six. Consequently finite lists of
them are determined by the deepest reading. Their characters
$\chi_q(z)=e(\pi(qz))$, $e(t)=\exp(2\pi i t)$ with $q\in\mathbb Z[1/6]$
span a dense algebra of continuous tests. Use row frequencies
for products of solenoids.

## 1. Two invariances

Depth shift by one acts by $D$, except for a boundary
of mass $1/L$. Time shift by one acts by $F$ up to a
boundary of mass $1/N$ and the added term
$\iota(w_0/2^{d_j+s+1})$ in each coordinate, by
$2X'=3^{w_0}X+w_0$. Each translation vanishes in
probability since $s$ tends to infinity in probability.
The homeomorphisms commute, and invariance follows
by continuity. Put
$$
 C=FD^{-1},\qquad C(w,y,z)=(\sigma w,y,B^{w_0}z).
$$
On a joint ergodic component of $C,D$, each tape factor
is shift-ergodic by lifting invariant events. Given $w$,
the conditional law of $y$ is shift-invariant by $D$.
Its average is the extreme law $\nu$, so almost every
conditional law equals $\nu$. For $p=0$ the entire
departure sequence is zero almost surely. Then $C$ acts
as the identity and the formula follows.

For $p>0$ condition on $w_0=1$ and call the resulting
$z$ law $\rho$. The first return of $C$ acts by
$(w,y,z)\mapsto(Uw,y,Bz)$, where $Uw=\sigma^{g(w)}w$
and $g$ is the first positive date of a one. This map
and $D$ are jointly ergodic. Indeed, recurrence and
ergodicity of $\mu$ give returns in both directions
almost surely and the tower covers the component.
The return preserves the conditional probability by
partition into return times and invertibility. A joint
invariant event on this section extends to an invariant
event on the whole tower because $D$ preserves the roof.
Thus $\rho$ is invariant and jointly ergodic for $A,B$.
This holds for each scalar row as well.

## 2. A split independent of the marks

Project a row to the circle by $\pi$. Its factors under
doubling and tripling are jointly ergodic, since sets
invariant under both inverse images lift to joint
invariant sets. Apply
[[../library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|Rudolph's circle dichotomy for 2 and 3]].
If the circle law is Lebesgue, every inverse-six reading
has that law by invariance, giving Haar on $S$ by character
uniqueness. Otherwise doubling has zero entropy on the
circle. The same holds on $S$ because each inverse-six
reading is itself a circle factor for doubling with the
same law, and the increasing factors generate.

Sums of zero rows have zero entropy by subadditivity on
a joining, applied first to product partitions. Nonzero
integer multiples of Haar are Haar by character uniqueness.
This shows $K$ is a subgroup and saturated. Integral
elementary divisors give the stated basis. Every frequency
$q$ outside the rational span of $K$ gives a Haar scalar
row, by clearing denominators and undoing an invertible
power of six.

Even given $w$ on the section these rows are Haar. Indeed
the conditional laws are $A$-invariant by $D$, and Haar
is $A$-ergodic. For the latter, invariance makes the
Fourier coefficients of an invariant square-integrable
function constant along each doubling orbit. Every nonzero
orbit is infinite, forcing those coefficients to vanish.

For bounded $f(w),g(y)$ consider the mean of
$\chi_q(z) f(w) g(y)$ on the section. By the return map
we can replace the first two factors by
$$
             M^{-1}\sum_{i=0}^{M-1}\chi_{3^i q}(z)f(U^i w).
$$
Distinct terms are orthogonal by conditioning on $w$,
since $(3^i-3^j)q$ stays outside the span. The norm in
$L^2$ is at most $\|f\|_\infty/\sqrt M$, so the mean
vanishes. Adding a frequency from the first basis rows
keeps any nonzero frequency of the remaining rows outside.
Products of tape tests and these characters determine
the joint law. This proves independence on the section.

Each positive level of the tower restricts the original
$w$ by the roof and multiplies all rows by $B$ once.
Haar and the splitting survive each such operation and
hence the mixture. Also the full $z$ marginal is absolutely
continuous with respect to $\rho$, since each level gives
a restricted image under the identity or $B$, and
$B_*\rho=\rho$.

## 3. Counting names along a direction

Write $Q=F^uD^v$. The entropy of the product tape factor is
$|u|h(\mu)+|u+v|h(\nu)$ by independence and the entropy
of powers. We give direct bounds for partitions including
finitely many tape positions and finite continuity
partitions of the two groups of rows. Use boxes in
finitely many characters with boundaries of marginal
measure zero, refining to generate the Borel sets.
Enlarge the tape partitions to determine each multiplier
up to the next step of $Q$. This needs at most $|u|$
additional departure symbols per step, also for negative
$u$. The resulting tape names still cost at most the
factor rate in the limit.

On a zero row the cumulative multipliers through $n$
steps have both integer exponents in $[-cn,cn]$ for
a fixed integer $c$. After clearing fixed denominators
by $6^l$, the needed character readings are integer
multiples of $\pi(6^{-cn-l}z)$ of size at most
$O(6^{2cn+l})$ in the multiplier. Hence $O(n)+O_\delta(1)$
binary digits there suffice for error $\delta$. On the
section the digits cost $o(n)$ in entropy for fixed
$\delta$ by doubling entropy zero and invariance. This
argument uses only doubling, with no subadditivity
assumption on products of commuting maps.

For the full law, restrict the density relative to the
section marginal to where it is at most $M$. Denote
the omitted mass by $\epsilon_M$. By concavity the
weighted entropy of the restricted part is at most
$M$ times the section entropy, since its measure is
dominated by $M$ times that law. The total cost is
at most $1+M o(n)+\epsilon_M O_\delta(n)$. Send $n$
and then $M$ to infinity. To correct a predicted name on
$k$ cells at mean error $e$ costs at most
$n(H_2(e)+e\log k)$ by the chain rule, error flags,
and concavity. By stationarity $e$ is bounded by
the probability of a boundary neighborhood shrinking
with $\delta$. Thus these rows add zero rate.

For a Haar coordinate the exponents after $i$ steps are
$ai$ and $b_i$, where $b_i$ counts ones in $[0,ui)$
for $ui\ge0$, and is minus their count in $[ui,0)$
otherwise. By the ergodic theorem $b_i/i\to b$ almost
surely. Put
$$
 M_n=\max_{0\le i<n}(ai+\theta b_i)
       +\max_{0\le i<n}(-ai)+\max_{0\le i<n}(-\theta b_i).
$$
Use the maximum metric of the three places, passed to
the quotient. For fixed small $\delta$ the Haar measure
of points staying within $\delta$ of a given point at
all these dates with the same tape is comparable to
$2^{-M_n}$, with constants depending on $\delta$ and
the direction alone. Indeed a nonzero lattice vector
has maximum norm at least one. Successive multipliers
belong to a fixed finite set, so for small enough
$\delta$ the lifts of differences of norm below
$\delta$ propagate without a lattice adjustment.
The three initial radii are therefore $\delta$
divided by the respective maximal expansion factors
at the three places. Local Haar volume is product
volume up to normalization and bounded rounding of
the two finite radii. For $r$ coordinates take the
$r$th power.

For an upper bound, at each possible finite tape itinerary
take a maximal separated set for this maximum over dates.
Disjoint half-radius balls bound its size by
$O_\delta(2^{rM_n})$. Send a covering center and correct
partition names near boundaries as above. For a lower
bound use a partition of mesh below $\delta$. Given
the entire tape, each atom of its name has probability
at most $O_\delta(2^{-rM_n})$ by the splitting. The
conditional entropy thus adds at least
$r\mathbb E M_n-O_\delta(1)$ to each finite tape
partition's name entropy. Since
$\max_{i<n}|b_i-bi|=o(n)$ almost surely, bounded
convergence gives (3) after division by $n$ and refinement.
Omitting $y$ simply deletes its contribution.

## 4. Coding consecutive bands

Take a further subsequence realizing the upper limit
in (4). Retain also the two-sided strings $e_j(i)$ of
bits of $X$ at positions $d_j+s+i$, padding negative
positions by zero. In a weak limit $D$ shifts these
strings by one. Condition on the original joint component
label. This label is $D$-invariant, so the extended laws
are stationary in depth. No time shift on ambiguous
expansions is needed.

On a positive-frequency component the first $j$ bit
strings have joint entropy rate exactly $r_j$. Apply the
splitting to those coordinates alone. Their $A^{-1}$
rate without the tapes is $r_j$, by the zero-row argument
with fixed multipliers and the Haar calculation in
Section 3. Given the coordinates the identities
$$
 \pi(A^{-i}z_j)=\sum_{l\ge1}2^{-l}e_j(i-l)\pmod1
                  \quad(i\in\mathbb Z)
$$
hold by continuity. There are at most two expansions
at a given endpoint, and any three distinct entire
strings would differ already before some common endpoint.
Thus the conditional cost of all bit names given the
first $j$ solenoid coordinates is at most $j$ bits.
This adds zero rate. Equivalently for each fixed block,
approximate conditioning on the coordinates by finite
partitions, tile by this block, then let its length grow.
Conversely the bits give the circle projections of the
$r_j$ independent Haar combinations. In reverse depth
these run by doubling, giving the lower bound $r_j$
since entropy is unchanged by reversing the bit shift.

At a fixed length $l$, pool the valid starts $0\le s\le L-l$
and write $E_j=e_j[0,l)$ and $Y_j=y_j[0,l)$. All bits
of $X$ below position $d_j+s$ are already known when
encoding the next block in increasing order. If $q=d_j+s$
and $X=x+2^q v$ with $0\le x<2^q$, then
$$
 T^q X=T^q x+3^{J_q(x)}v
$$
where $J_q$ counts odd departures and $T(0)=0$. This
follows by propagating the difference through identical
branches. The two lifts at each new bit give opposite
next parities, so $Y_j$ specifies the displayed state
modulo $2^l$ and the odd multiplier then recovers $E_j$.

Use a finite label $P$ recording the zero-frequency case
and the prefix rank increments, all zero or one since
$K$ restricts by intersection. Use the bound increments
one throughout at zero frequency. The labels are measurable
by the countable row tests on the conditional laws.
At finite $N$, assign a randomized label at each block
using the limiting conditional law of $P$ given the
tuple of all $E_i,Y_i$ there, arbitrary on null tuples.
This gives convergence of the pooled finite tables since
trimming the end costs at most $(l-1)/L$ in mass.

Send the label at cost at most $\log|\operatorname{range}P|$.
On a zero increment charge $H(E_j\mid E_{<j},P=c)$ on
label $c$, since the earlier bands are known. On a unit
increment charge $H(Y_j\mid P=c)$ instead. These bounds
in entropy units follow by adding the label to the
chain rule and dropping information after decoding.
Tile each band at each of the $l$ starting offsets modulo
$l$ and average, charging at most $2l$ uncovered bits
per band. Each valid start occurs once with weight $1/l$.
Dropping the start as conditioning gives the pooled costs
above averaged over $c$, times $(L-l+1)/l$ per band.

Divide by $L$ and take the subsequential limit at fixed
$l$. Now let $l$ increase. On a zero increment the
difference of the two prefix block rates is zero.
On a unit increment the rate is the mean of $h(\nu_j)$
on the cell. Here finite-alphabet rates are affine on
stationary mixtures, including nonergodic mixtures.
Indeed, for any fixed block size partition the mixing
laws into finitely many cells of close block laws.
The cell label costs bounded entropy and subadditivity
bounds the rate above by the mean block cost per symbol
up to arbitrarily small error. Increase the block size
and use bounded convergence. Concavity gives the reverse
bound. The label costs disappear, proving (4).

## 5. Counting distinct sites

On cycles the delayed marginals equal the departure
marginal. On prefixes the shifted averages differ by
at most $2mL/N$ on tests bounded by one. Under the last
hypotheses of the statement, extremality thus identifies
all marginal tape laws on almost every component.
Sites are distinct, since any repetition on a ray forces
eventual periodicity. Over all $N$ dates
$$
 \log(x_N/x_0)=\theta J_N-N+
   \sum_{t<N,\ x_t\ {\rm odd}}\log(1+1/(3x_t)).
$$
The sum is $O(\log N)$ by distinctness. The left side
vanishes on a cycle and is bounded below on a fixed ray.
Thus $p\ge1/\theta$ for the common law. Finally condition
on $X<2^{mL}$. These $\gamma_N N$ residues are distinct
and equiprobable. Conditioning on the indicator can only
decrease entropy, proving the last bound.
