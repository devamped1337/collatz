---
name: research/models_computation/prime_lifts/separated_visits
desc: |
  Joint visit probabilities on integer rows with separated
  powers of three. The same probabilities enter the upper
  bound with two prime requirements.
tags: []
sources:
  - "P. Corvaja and U. Zannier (2005), rational Subspace Theorem on page 741"
created: 2026-12-26T08:33:27Z
updated: 2026-12-26T08:33:27Z
---

# research/models_computation/prime_lifts/separated_visits

***

This part of the [[research/models_computation/prime_lifts/_index|prime lift reports]] uses
the finite-place rational Subspace Theorem as specified in
the [[research/models_computation/prime_lifts/sparse_words|word estimate]]. It uses no prime
distribution assumption.

## 1. The required comparison

Write $X=2^B$, $\theta=\log_2 3$, $\gamma=1-\theta/2$.
Normalize any nonnegative weight of the form (1) of the
word estimate on the integer octave $X<n\le2X$. For a fixed
number of rows let
$$
 Y_i=3^{e_i}n+b_i,\qquad
       0\le e_i=O(B),\qquad 0\le b_i\le3^{e_i}X^{o(1)}
$$
with integer coefficients. Suppose
$$
                   |e_i-e_j|/\sqrt B\to\infty\quad(i\ne j).    \tag{1}
$$
Use fixed marks $f_i={\bf1}_{P(y_i)}$ for positive targets
$y_i$, with means $d_i$ from
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].
Then the joint visit probability tends to $\prod_i d_i$.
Here and below the weights may vary with all the data,
given the stated bounds.

Along a subsequence take limits of all $e_i/B$ and group
equal limits. Write $e_c$ for the minimum exponent in
group $c$. Thus $a_i=3^{e_i-e_c}=X^{o(1)}$ within the
group. This subsequence argument also gives uniformity
whenever the minimum in (1) tends to infinity.

## 2. Approximating a visit

Use the update, rounding and cell projection arguments of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, Sections 3–6]].
Here are details of their use on these rows. Fix small
$\delta>0$ and take an even terminal time $t_c$ with
$$
             \gamma t_c=\theta e_c+(1-\delta)B+O(1).
$$
At an even date $0<t\le t_c$ and prescribed centered count
$j=O(\sqrt B)$ use the site
$$
                   Z_i(t,j)=\lfloor3^{t/2+j}2^{-t}Y_i\rfloor.
$$
At zero take only $j=0$. All these sites are at least
$X^{\delta-o(1)}$. A run of even length $l$ and an even
delay $h$, each a small fixed multiple of $B$ up to rounding,
will have $l+h<\delta B/4$. Thus the old and new sites in
any comparison avoid the fixed targets through verification
by the deterministic bound $T^u x\ge2^{-u}x$.

At $t>0$ write $R=\lceil B^{2/3}\rceil$ and
$$
  w_i+v_i=3^{t/2-R}2^{-t}Y_i,\qquad
  w_i\in\mathbb Z,\quad 0\le v_i<1 .
$$
Use $w_i=Y_i,v_i=0$ and suppress $R$ at zero. The
single-run word estimate with $W=1$, $\rho=\delta/2$
allows a uniform word of $l+h$ bits of $w_i$ and an
independent uniform fraction at positive dates proportional
to $B$. Choose the maximum length and delay small enough for
that estimate before choosing any gaps. Indeed the common
coordinate $P=3^{e_c+t/2-R}2^{-t}n$ gives $w_i+v_i=a_iP$
plus a fixed translation. Multiplication by the odd integer
$a_i$ preserves uniform circle measure modulo $2^{l+h}$,
and each base word needs only $X^{o(1)}$ fractional cuts.
At zero use the binary class estimate and the odd slope.

The count update reads just $l$ bits,
$$
                  j\longmapsto j+J_l(3^{j+R}w_i)-l/2 .
$$
The increment has the centered binomial law on a uniform
word. By [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
the count agrees with the count from $Z_i(t,j)$ except
with probability $O(\sqrt{(1+R)/l})+o(1)$. The shift
$\lfloor3^{j+R}v_i\rfloor$ is fixed given the fraction.
Only the low bits matter when testing agreement in count
and site, since agreement in adjusted counts makes the
final slopes equal.

At the end of the run round this update to a finite grid
with error $\le\lambda\sqrt B+1$ on a covered range, or hold
the input $j$ across a short gap. With $z=Z_i(t,j)$,
$z'=Z_i(t+l,j')$ for this choice $j'$, and
$g=j+J_l(z)-l/2-j'$, the word identity gives
$$
            |T^l z-3^g z'|/(1+3^g)\le U_l+1,
        \qquad T^l z=3^{J_l(z)}2^{-l}z+U_l .
$$
In fact the ratio of the unrounded site scales is
$3^{l/2+j'-j}2^{-l}<1$. Conditional on the fraction and
first $l$ bits, $T^l z$ and $z'$ have slopes
$3^{j+R+J_l(z)}$ and $3^{l/2+j'+R}$ in the remaining
quotient, omitting $R$ at zero. Order the pair by slope
and apply L14135 with gap $|g|$ on $h$ fresh bits. Under
fair bits $\mathbb E\sqrt{U_l}=O(1)$ by conditioning one
step at a time, with multiplier
$(1+\sqrt3)/(2\sqrt2)<1$ and bounded additive term.
On the covered range, the probability that either
$$
      T^{l+h}z=T^h z',\qquad
      j+J_{l+h}(z)=l/2+j'+J_h(z')
$$
fails is $O(\lambda\sqrt{B/h})+o(1)$. For a hold the
bound is $O(\sqrt{l/h})+o(1)$ by the binomial deviation.
For a fixed word the floors and update use only $X^{o(1)}$
fractional cuts, since the initial rounding multiplier
is $3^{O(R)}$ and the scale then contracts. Hence the
failure probabilities transfer. On either kind of success
the visit marks agree.

Within each group use common retained intervals with small
gaps at both ends and between consecutive intervals. First
fix a delay and a fixed number of intervals of sufficiently
small length as above. They can be nearly equal and bounded
below in units of $B$ independently of sufficiently small
gap lengths. For each interval in order choose grid ranges
in units of $\sqrt B$ sufficiently large for the binomial
tails from all previously possible inputs, then meshes
sufficiently fine for the rounding errors. Only then choose
the gaps sufficiently short, still positive fixed multiples
of $B$, with common final length $\epsilon B+O(1)$.
Sum the unconditional errors over these finite lists of
inputs. No conditioning on how an input was selected is
needed. By equality of the marks at successive sites this
makes the error of using the final grid marks arbitrarily
small. The delays just test agreement and may overlap
later intervals.

## 3. Separating the retained intervals

Use bins of length $\lfloor X^W\rfloor$ with
$W=1-\delta-\gamma\epsilon/2>1/2$. For every fixed
terminal grid point $Z_i(t_c,j)$ the range is at most
$X^{\delta+o(1)}$. Hence by monotonicity only a vanishing
fraction of bins meet any floor change. The weighted bin
law is asymptotically uniform by the word estimate. The
partial end bin has negligible mass by enlargement.

For each retained interval of each group the comparison
experiment uses **one common** uniform word and fraction
for $P$ at its start, computing all rows from that same
coordinate. Different intervals and groups are drawn
independently of each other and of the bin. The following
argument justifies this for the probabilities of grid
histories, including a bounded test of the bin.

Fix one history. For each transition indicator subdivide
the interval into $M$ nearly equal even cells. The proof
of L13794, Sections 4–5, applies within its single-run
model. The multiplier from the beginning of the interval
to an interior date $u$ steps later is $3^{u/2}2^{-u}$.
Given the fraction and preceding bits, the next cell word
is uniform by its odd multiplier in the unread bits.
Cell composition gives the whole count up to $o(1)$
failure at fixed $M$. Indeed at each fixed boundary the
centered count is within $R/2$ and the accumulated offset
at most $B^4$ off a set of probability $o(1)$ by the same
moment bounds. The two starts for the next cell then have
equal slope in the remaining quotient and differ by at most
$B^4+1+3^{2R}$. The L14135 failure bound there is $o(1)$.

Resampling cell $j<M$ changes the two resulting exponents
in mean absolute difference by $O(\sqrt{B/M})$. On the
remaining cells the two counts agree after adjustment
except with probability $O((M-j)^{-1/2})+o_M(1)$ by
the same composition and L14135, as in (6) of L13794.
Thus the sum of squared resampling errors is $O(\sqrt M)$
in the limit. Decomposing by subsets of independent words
counts each squared norm with weight twice the subset size.
Retaining subsets of size at most $M^{3/4}$ costs
$O(M^{-1/8})+o_M(1)$ in mean absolute error and gives
a test bounded by $3^M$ by expanding each centering.
By single-run comparison the same error applies to the
sampled test. Here $o_M(1)$ tends to zero as $B$ grows
at fixed $M$.

Choose subdivision counts successively large, absorbing
the suprema of earlier projections in each next error.
Require also that the total selected length per product
be within the sparse budget of the word estimate, now with
$\rho=\gamma\epsilon/3$. This is possible since each
transition uses $O(BM^{-1/4})$ bits. Expand the projected
product and merge overlapping or touching selected cells
within each group, which never bridges an omitted gap.
For a merged run its base word and fraction determine all
selected words. At displacement $u$ the real multiplier
is $a_i3^{u/2}2^{-u}\le X^{o(1)}$, with a known translation.
Hence only $X^{o(1)}$ fractional cuts are needed. The
spacing of strictly disjoint runs can be taken proportional
to $B$ by using the same evenly rounded subdivision
endpoints for matching rational fractions of an interval.
All numbers of cells are fixed for this argument.

The sparse word comparison therefore factors the expectation
by retained intervals and bins up to $o(1)$. Within each
interval its factor is the one from the whole common word
experiment up to $o(1)$ by the single-run comparison on
the octave, since the factors are bounded for fixed
subdivisions. Undo the projections there and let the
approximation costs decrease. This proves the stated
comparison, summing over the fixed list of histories.

## 4. Counts within a common word

In a retained interval of length $l$, fix the input counts
$j_i=O(\sqrt B)$ and the common fractional part. The arguments
of the updates modulo $2^l$ have the form
$$
            3^{R+j_i}(a_i V+c_i)
$$
for fixed integers $c_i$ and one uniform word $V$. The
centered count increments divided by $\sqrt l$ converge
jointly to independent centered normals of variance $1/4$.

Indeed reveal the bits of $V$ successively. The sign
$(-1)^{T^s x}$ of each current site is conditionally fair,
and each pair product is measurable before bit $s$ is
revealed since toggling that bit flips both signs. For two
rows the ratio of the slopes in the unread quotient at
date $s$ is three to the power
$$
          e_i-e_j+j_i-j_j+J_s^{(i)}-J_s^{(j)} .
$$
The difference of counts is $O_P(\sqrt B)$ uniformly by
the fair marginal laws. By (1) the absolute exponent divided
by $\sqrt B$ tends to infinity in probability. It is also
$O(B)$. Take a delay $u=\lfloor B^{3/4}\rfloor$. The order
of three modulo $2^{u+1}$ is $2^{u-1}$, by squaring from
$3^2=1+8$ and doubling the order thereafter. Thus the
least absolute exponent representing this multiplier is
its actual absolute exponent for large $B$. By
[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]]
the conditional expected pair product $u$ steps later
tends to zero in first mean uniformly in the earlier
date and translations. The hypotheses hold because either
odd slope permutes the remaining low bits, and the ratio
is taken modulo $2^{u+1}$. In the second moment of the
average pair product, date pairs less than $u$ apart
cost $O(u/l)$ and the others give $o(1)$ by conditioning
$u$ steps before the later date.

This proves the normal limit directly. For a fixed linear
combination of centered parity bits divided by $\sqrt l$,
write $D_s$ for each increment and $V_s$ for its conditional
second moment given earlier bits. Then $\sum V_s$ is bounded
and converges in probability to one fourth the sum of
squared coefficients. Since $|D_s|=O(l^{-1/2})$,
the conditional mean of $\exp(iD_s+V_s/2)$ is
$1+O(l^{-3/2})$. Telescoping, with the moduli of partial
products bounded, gives the Gaussian characteristic
function in the limit. The calculation is uniform over
the fixed input ranges and intercepts.

## 5. Averaging the terminal marks

At fixed $\delta$, each fixed grid experiment can therefore
use independent Gaussian increments before rounding.
Pass to subsequences to fix limiting interval lengths in
units of $B$. Grid boundaries can be chosen at fixed scaled
positions, and normals give zero mass to each boundary.
The variance per row after scaling the total by $\sqrt B$
is the total retained length divided by $4B$ in the limit.
By taking the grids fine, their ranges wide and the gaps
short as in Section 2, the terminal exponents can be coupled
within arbitrarily small multiples of $\sqrt B$ of
$\lfloor Z_i\sqrt B\rfloor$, except for arbitrarily small
probability, where $Z_i$ are independent centered normals
of variances
$$
               (1-\delta+\theta\lim e_i/B)/(4\gamma).
$$
Indeed add the same Gaussian increments and bound the sum
of rounding errors on the covered ranges. The omitted
variance tends to zero with the gap lengths. All comparisons
use fixed grids before the limit in $B$.

The common bin for the terminal grid marks may be supplied
by a uniform real $z\in[1,2]$, by the floor-change estimate
of Section 3 applied to all the grid points. The mark
argument at centered exponent $j$ is then
$$
  \left\lfloor 2^{b_i'}3^j
       \left(z+\frac{b_i}{3^{e_i}X}\right)\right\rfloor,
     \qquad b_i'=B+\theta e_i-\gamma t_c=\delta B+o(B).
$$
For two exponents $O(\sqrt B)$ differing by $g\ge0$,
the larger-scale floor equals three to the power $g$ times
the smaller-scale floor plus an integer in $[0,3^g)$.
Given the fractional part at the smaller scale the offset
is fixed and its integer part is uniform modulo
$2^{\lfloor\delta B/3\rfloor}$ up to exponentially small
error by complete periods. Neither argument can visit
the target so early. Thus L14135 bounds disagreement of
the two marks by $O((1+g)/\sqrt{\delta B})+o(1)$.
Truncating Gaussian tails first, this justifies replacing
the grid exponents by the independent Gaussian choices
in the averaged marks. Closeness in distribution alone
would not justify this step.

Finally use `tracks_normal_averages` in
`paper/parts/p02_two_starts/several_tracks.tex`. In its
notation a mark $f$ is bounded and invariant under $T$
outside a finite set, extended by zero on nonpositive
integers. For any fixed centered normal $Z$ of positive
variance and $b'/B\to\delta$ at fixed $\delta$, it gives
on each compact interval $I\subset(0,\infty)$
$$
 \lim_{\delta\downarrow0}\limsup_{B\to\infty}
 \left\|\mathbb E_Z f(\lfloor2^{b'}3^{\lfloor Z\sqrt B\rfloor}z\rfloor)
                          -d(f)\right\|_{L^2(I)}=0.
$$
Here $f_i$ has defect at most at $y_i$. All translated
intervals are contained in $[1,3]$ for large $B$. Replacing
the displayed variances by their limits at $\delta=0$
costs $O(\delta)$ in total variation, since the integral
of the absolute derivative of the normal density in the
variance is bounded on compact positive variance ranges.
The conditional expectation given $z$ factors into the
separate averages. Their product tends in first mean to
$\prod_i d_i$ in the stated order of limits. This gives the
reported visit law. It requires the gaps in (1) and gives
no independence claim for bounded exponent differences.
