---
name: theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample
desc: |
  A single measure gives the leading mass of every fixed nonempty
  pattern of low Walsh digits. Conditional on reaching the lowest
  u positions, the rescaled sample has a Brownian compact limit
  even for arbitrarily slow growth of u. One ordinary Fourier
  frequency recovers its support and the joint limits of digit mass.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
id: L15457
statement: |
  Assume the finite-place rational Subspace Theorem. Take shortcut
  T(2x)=x, T(2x+1)=3x+2, gamma=1-(log_2 3)/2, J_t the count of odd
  departures before t. Fix E of positive integers with #(E through X)
  =O(X^eta), 0<eta<1, and f bounded real invariant under T off E
  with positive natural variance V, extended by zero at zero.
  On uniform N-bit x let V_N be its sampled variance. Give each
  nonempty subset D of positions [0,N), numbered from zero lowest,
  mass |E f(x) chi_D(x)|^2 / V_N for A_N, with chi_D the Walsh sign
  for the sum of those bits. Put c_N=2 sqrt(gamma/(pi N)).
  With T(0)=0 in lifts, for u-bit v,w let D_u(v,w) be the L15458
  affine distance of 3^J_u(v) m + T^u v and its counterpart for w.
  For any random pair of u-bit words, 1<=u=o(N), independent of
  a common uniform (N-u)-bit m, use x=2^u m+v,y=2^u m+w and
  P_*=E erf(D_u(v,w)sqrt(gamma/N)). At target (0,0) the failure
  probability and E(f(x)-f(y))^2/(2V_N) equal P_* up to
  o(P_*)+O(2^(-cN)) for some c>0. The L15458 joint errors for W
  equal to T off E have the same bound with failure mass P_*,
  defining labels and offsets arbitrarily at zero. For uniform
  marginal words one may use c_N E D_u with error o(sqrt(u/N)).
  There is a unique measure Lambda on nonempty subsets of the
  nonnegative integers finite on min A<u such that for fixed u
  and nonempty D in [0,u), Pr(A_N restricted to [0,u) equals D)
  divided by c_N tends to the Lambda mass of that event, equal to
  -E chi_D(v) chi_D(w) D_u(v,w)>0 for independent uniform words.
  C_u=Lambda(min A<u)=E D_u(v,w) for these words.
  When u tends to infinity with u=o(N), C_u~sqrt(u/(pi gamma))
  and P_u=Pr(min A_N<u)~(2/pi)sqrt(u/N). For fixed 0<=a<c<=1
  the hit probability on [floor(au),floor(cu)) is asymptotic to
  P_u sqrt(c-gamma a). Given a hit below u, under either A_N or
  Lambda, K={i/u: i in A,i<u} converges in Hausdorff law to the
  union of [t,min(1,t/gamma)] for V_0<=t<=1 with B_(t-V_0)=0.
  Here Pr(V_0<=t)=sqrt t on [0,1] and B is independent standard
  Brownian motion from zero. Its component count is geometric
  on 1,2,... with parameter p=sqrt(1-gamma), independent of
  coverage of one, of probability p.
  The pairs of K and nu=(1/u) sum_(i in A,i<u) delta_(i/u)
  under these conditional laws have the same subsequential
  limits along the same indices, using weak topology on measures.
  The same holds using a frequency xi drawn from the squared
  ordinary Fourier coefficients of f on Z/(2^N) at nonzero
  frequencies divided by V_N, conditioned on at least one binary
  digit transition i<u. Use the terminating fractional expansion
  from index zero and a transition when bits i,i+1 differ. This
  event has probability asymptotic to P_u. Use transition locations
  i/u for K and weights sin^2(pi 2^i xi)/u at all i/u for nu, i<u.
  In every limit nu has density q supported on the limiting compact
  set with 0<=q<3/4 a.e. and E q(t)<=sqrt((1-gamma)t)/2 a.e.
  Write L(h)=L(0,|h|) for the L15458 translation distance. If the
  first u bits of x are fair except for at most k predictable
  prescriptions, remaining bits independent fair, h>=1 integral,
  u+log(2+h)=o(N), let ell_t be the distance of the affine lifts
  after t dates of x,x+h in the common unread quotient. Then
  |sqrt(1+E ell_t)-sqrt(1+L(h))|<=Ck also for stopping times t<=u.
  The same joint and squared-difference formulas for x,x+h hold
  with coefficient c_N E ell_u and error o((1+L(h)+k^2)/sqrt N).
  For S in [0,u) of size k put M_S=E L(sum_(i in S) e_i 2^i)
  with independent fair signs. If k>=1 and k=o(sqrt(M_S)),
  Pr(|A_N intersect S| odd)~c_N M_S/2.
  There is a unique symmetric positive locally finite measure M
  on the punctured circle with integral of 1-cos(2 pi h xi)
  equal to L(h) for all integer h. Its mass is infinite and
  (m_2)_*M=(M+(m_3)_*M)/2 there, m_j multiplication by j.
  Mix independent digit selections of probabilities sin^2(pi 2^i xi)
  against M to obtain Lambda_ord. Its mass on min A<u is
  asymptotic to C_u and its odd-intersection mass for S is M_S/2,
  differing from the Lambda mass by O(k sqrt(1+M_S)+k^2).
  For fixed 0<epsilon<1/2 the laws under Lambda and Lambda_ord
  conditioned on min A<u differ in total variation by o(1) on
  any at most (1/2-epsilon) log_2 u positions below u as u grows.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14102, L14132, L14136, L14140, L14560, L14562, L14682, L15458]
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_proof|_proof]]: Lift each low word to an affine map. Recover every fixed
nonempty pattern by inversion, identify the rare low hit by
varying the outer height, and count the components by restarting
Brownian motion at the first qualifying return.

[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/evidence/_index|evidence/]]: Compare the finite absolute count gaps with a sum of squares.
Verify mixed flip and refresh against a full Walsh transform
and test the two affine children including denominator three.

[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/joint_digit_mass|joint_digit_mass]]: Compare low digit patterns and their empirical mass to binary
transitions and trigonometric weights at one ordinary frequency.
Doubling bounds limiting densities, and tripling excludes
equality at the upper endpoint.

[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/ordinary_frequencies|ordinary_frequencies]]: Recover a symmetric measure on the punctured circle from the
metric on translations. Compare the resulting independent-bit
mixture and the Walsh measure after a low hit.

[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/prescribed_bits|prescribed_bits]]: Bound the cost of a prescribed bit by comparing the two affine
children in the full metric group. A stopped second moment
estimate gives an additive error also for sparse masks.

***

**Conditional on a hit at the low end of the Walsh sample,
the first hit has a square-root distribution on the new
scale. The later positions have a Brownian compact limit.**

## Statement

Assume the finite-place rational Subspace Theorem. Let
$T(2x)=x$, $T(2x+1)=3x+2$ on positive integers,
$J_t$ count its odd departures before date $t$, and
$\gamma=1-(\log_2 3)/2$. Fix a set $E$ of positive integers
with $\#(E\cap[1,X])=O(X^\eta)$ for some $0<\eta<1$.
Fix bounded real $f$ with $f(Tx)=f(x)$ off $E$ and positive
natural variance $V$. Extend it by zero at zero.

On a uniform $N$-bit input let $V_N$ be the variance of
$f$. Number bits from zero at the low end. For large $N$
sample a nonempty set $A_N$ of positions by
$$
 \Pr(A_N=D)=\frac{|\mathbb E f(x)\chi_D(x)|^2}{V_N},
 \qquad \chi_D(x)=(-1)^{\sum_{i\in D}b_i(x)},\qquad
 c_N=2\sqrt{\gamma/(\pi N)} .
$$
Here $b_i$ denotes bit $i$. For $u$-bit words $v,w$ set
$$
 \Phi_v(m)=3^{J_u(v)}m+T^u v,\qquad
 D_u(v,w)=\operatorname{dist}_{\rm aff}(\Phi_v,\Phi_w),
$$
using $T(0)=0$ in the lifts. The affine distance of [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]]
uses $L(d,I)$, the limiting fair mean of
$|d+J_t(3^d x+I)-J_t(x)|$, when the map of larger slope
equals $3^d$ times the other plus $I$.

### Couplings and fixed patterns

Take $1\le u=o(N)$. For any random pair of $u$-bit words
independent of a common uniform $(N-u)$-bit $m$ put
$$
 x=2^u m+v,\quad y=2^u m+w,\quad
 P_*=\mathbb E\operatorname{erf}(D_u(v,w)\sqrt{\gamma/N}) .
$$
For any fixed map $W$ of positive integers equal to $T$
off $E$, the probability of never matching at equal dates
with equal odd counts, and $\mathbb E(f(x)-f(y))^2/(2V_N)$,
both equal
$$
 P_*+o(P_*)+O(2^{-cN})
$$
for some $c>0$. Use arbitrary labels and offsets at zero.
The joint errors of L15458 at target $(0,0)$ obey this
same error bound with predicted failure mass $P_*$. Thus the
two failure indicators for $W,T$ differ, labels differ on
agreement, or a prescribed square of radius $o(\sqrt N)$
is hit on failure, each with probability at most that error.
The ordered label measure on failure is $P_*\mu\otimes\mu$
up to the same total variation error. The label is the first
$T$ hit of $E$ or the tagged $T$ component on avoidance,
of natural law $\mu$. These assertions about sites and
labels do not use $f$. For uniform marginal words one may
instead use $c_N\mathbb E D_u$ with error $o(\sqrt{u/N})$.

There is a unique measure $\Lambda$ on nonempty subsets
of the nonnegative integers, finite on each event $\min A<u$,
such that for fixed $u$ and nonempty $D\subseteq[0,u)$,
$$
 \begin{aligned}
 \lim_{N\to\infty} c_N^{-1}\Pr(A_N\cap[0,u)=D)
   &=\Lambda(A\cap[0,u)=D)\\
   &=-\mathbb E\chi_D(v)\chi_D(w)D_u(v,w)>0,\\
 C_u=\Lambda(\min A<u)&=\mathbb E D_u(v,w)
 \end{aligned}
$$
for independent uniform words $v,w$.

### A growing low interval

As $u\to\infty$ with $u=o(N)$ we have
$$
 C_u\sim\sqrt{\frac{u}{\pi\gamma}},\qquad
 P_u=\Pr(\min A_N<u)\sim\frac2\pi\sqrt{\frac uN}.
$$
For fixed $0\le a<c\le1$ the hit probability on
$[\lfloor au\rfloor,\lfloor cu\rfloor)$ is asymptotic to
$P_u\sqrt{c-\gamma a}$. Condition on a hit below $u$,
under either $A_N$ or $\Lambda$, and put
$$
 K=\{i/u:i\in A,\ i<u\},\qquad
 \nu=\frac1u\sum_{i\in A,\ i<u}\delta_{i/u}.
$$
Then $K$ converges in Hausdorff law to
$$
 K^\circ=\bigcup_{\substack{V_0\le t\le1\\B_{t-V_0}=0}}
                [t,\min(1,t/\gamma)]
$$
where $\Pr(V_0\le t)=\sqrt t$ on $[0,1]$ and $B$ is
independent standard Brownian motion from zero. With
$p=\sqrt{1-\gamma}$, its component count has probability
$p(1-p)^{j-1}$ at each $j\ge1$. It is independent of the
event $1\in K^\circ$, which has probability $p$.

The pairs $(K,\nu)$ under both conditional laws have the
same joint subsequential limits along the same indices,
using weak convergence of measures. A third sampling rule
has the same joint limits. Give each nonzero frequency
$\xi=j/2^N$ the mass
$|\mathbb E_x f(x)e^{-2\pi i x\xi}|^2/V_N$ on the cyclic
cube. Number fractional binary digits from zero and use
terminating expansions. Condition on at least one transition
between digits $i,i+1$ with $i<u$, an event of probability
asymptotic to $P_u$. Take $K$ to be the set of these
transition locations $i/u$ and use
$$
 \nu=\frac1u\sum_{i<u}\sin^2(\pi2^i\xi)\,\delta_{i/u}.
$$
In every joint limit the measure has density $q$ supported
on the limiting compact set, with
$$
 0\le q<3/4\text{ almost everywhere},\qquad
 \mathbb E q(t)\le\tfrac12\sqrt{(1-\gamma)t}
                   \text{ for almost every }t.
$$
In particular the upper limit of the expected fraction of
selected positions under the conditional Walsh law is at
most $\sqrt{1-\gamma}/3$.

### Prescribed digits and flips

For integer $h$ abbreviate $L(h)=L(0,|h|)$. Expose the
first $u$ bits of $x$ from low to high. Before each draw
one may use the past to prescribe its value, at most $k$
times in all. The other bits, including every bit above the
word, are fresh and fair. Let $h\ge1$, $u+\log(2+h)=o(N)$.
For $x,x+h$ let $\ell_t$ be the distance of their affine
lifts after date $t$ in the common unread quotient.
At every stopping time $t\le u$,
$$
 |\sqrt{1+\mathbb E\ell_t}-\sqrt{1+L(h)}|\le Ck .
$$
The same joint and squared-difference formulas as for the
low words hold for $x,x+h$ with predicted mass
$c_N\mathbb E\ell_u$ and error $o((1+L(h)+k^2)/\sqrt N)$.

For $S\subset[0,u)$ of cardinality $k$ set
$$
 H=\left|\sum_{i\in S}\varepsilon_i2^i\right|,\qquad
 M_S=\mathbb E L(H)
$$
with independent fair signs. For $k\ge1$,
$k=o(\sqrt{M_S})$, we have
$\Pr(|A_N\cap S|\text{ odd})\sim c_N M_S/2$.

### An ordinary Fourier measure for comparison

There is a unique symmetric positive locally finite measure
$\mathcal M$ on $(\mathbb R/\mathbb Z)\setminus\{0\}$
with
$$
 L(h)=\int(1-\cos(2\pi h\xi))\,d\mathcal M(\xi)
 \qquad(h\in\mathbb Z).
$$
It has infinite mass. For $m_j(\xi)=j\xi\bmod1$,
$(m_2)_*\mathcal M=(\mathcal M+(m_3)_*\mathcal M)/2$ on
the punctured circle. Mix independent selections of positions
$i\ge0$ with probabilities $\sin^2(\pi2^i\xi)$ against
$\mathcal M$ to obtain $\Lambda_{\rm ord}$. Its mass on
$\min A<u$ is asymptotic to $C_u$. Its odd-intersection
mass for $S$ is $M_S/2$, differing from the $\Lambda$ mass
by $O(k\sqrt{1+M_S}+k^2)$. For fixed $0<\epsilon<1/2$
the laws under the two measures conditioned on $\min A<u$
differ in total variation by $o(1)$ on any at most
$(1/2-\epsilon)\log_2 u$ positions below $u$ as $u\to\infty$.

## What it says

The chance of reaching a growing low interval is of order
$\sqrt{u/N}$ no matter how slowly $u$ grows. After a hit,
both the set of occupied positions and its empirical mass
can be studied through the binary expansion of a single
ordinary frequency. A different limit, at fixed positions,
gives a positive coefficient for every nonempty pattern.

## What it does not give

The density bound does not identify a unique law of the
density, and the interval equivalent requires positive
rescaled width. The comparison on growing lists concerns the
two infinite measures. No total variation approximation for
all growing patterns of the finite Walsh sample is asserted.
Positive limiting variance is essential. For the constant one
on positive integers extended by zero at zero, the finite
Walsh law is uniform on all nonempty subsets, giving inclusion
probability tending to $1/2$ even at a fixed low digit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]] treats resampling fixed macroscopic unions and
[[theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_index|L14140]] gives the compact law on the whole cube. The
macroscopic limit alone cannot resolve an event with vanishing
probability. Here the affine coefficient is independent of
the outer height. This gives the conditional compact law at
every growing sublinear scale, the joint comparison with
ordinary frequencies, and the measure of fixed patterns.
[[theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/_index|L14684]] represents the full affine metric by a cocycle on
partitions. The punctured circle representation here concerns
translations and gives a quantitative comparison of digit
projections.

**The search behind "new".** On 2026-12-26 the card author
searched the ledger, theory, research, and library for Walsh
samples, low positions, binary erasure, exceptional bits,
spectral samples, Fourier measures, the punctured circle,
negative type, and shift constants. The comparison included
`paper/parts/p02_two_starts/spectral_sample.tex` and
`paper/parts/p02_two_starts/pair_law.tex`. This is a local
comparison. No outside priority claim is made.

## Standing

Proved, tier 0. An Astra writer supplied the working arguments
on low words, prescribed digits, the conditional sample, and
the ordinary Fourier measures. A separate Astra reader,
independent of the writer and card author, checked the low
word and conditional arguments and supplied the extension
to arbitrary prescribed pairs. Another independent Astra
reader examined the punctured circle argument and its
normalization. The Astra card author read those arguments,
derived the proofs here, averaged the sign condition before
taking the ratio, and derived the power-of-two estimate
directly on fair bits. The inputs below were read for their
statements and use here. Their proofs were not rederived
for this card. No reading is a verification record.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]] supplies the sparse affine
comparison, its short-visit estimate, and the bound on
the difference between distance and gap. [[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]] gives
the right-invariant group metric and the one-step relation.
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]] gives strict positivity of the quadratic form on
distinct maps. [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]] gives positive densities for the
test mark. [[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]] supplies the fixed-union resampling limit
and [[theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_index|L14140]] the grid approximation and excursion intensity
used with a different starting law. [[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]] supplies the
mean-square law of typical translation distances. [[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]]
bounds the correlation away from small gaps in the estimate
of the mean density. The arithmetic inputs use the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem]]
over $\mathbb Q$ with fixed dimension and independent fixed
forms at $\infty,2,3$. The library checked the statement
against journal images. The theorem is assumed here.

## How to verify

Check [the lift and pattern inversion](_proof.md) and the
choice of auxiliary height. In [the prescription bound](prescribed_bits.md)
check the denominator three and the stopping time. For
[the joint limit](joint_digit_mass.md) check the energy
between the two resampling projections before normalizing.
In [the ordinary measure comparison](ordinary_frequencies.md)
check where the mass sent to zero is discarded. The
[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/evidence/_index|finite checks]] cover the exact
transform and lift identities.

## Roadmap

The conditional shape and the fixed-pattern coefficients
are determined. Identifying the law of the density in every
joint limit and obtaining a sharp asymptotic for a single
moving digit remain separate questions.
