---
name: theory/models_computation/tao_power_rate/L16001_arc_energies
desc: |
  On any open arc an escaping orbit forces energy at least
  of order log N times log log N in shortcut time, using the
  quantitative Subspace Theorem. A tapered observation in
  logarithmic time recovers escape density in the mean.
  Congruence restrictions on inverse rows reveal cycle poles.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, Theorem 3.1"
id: L16001
statement: |
  Use positive T(2x)=x,T(2x+1)=3x+2, binary logs and normalized
  circle length m. From p let b_i be the parity at date i,
  w_i the product of 3x/(3x+1) over earlier odd departures.
  Let F=sum w_i b_i z^i, F_R its truncation strictly before
  the first odd site above R (all dates if none), J_E the
  integral of squared modulus over E. I is any fixed open
  nonempty arc. For (a) and the second mean in (c) use
  Evertse and Ferretti (2013), Theorem 3.1.
  (a) Through N distinct steps (N+1 distinct sites) a
  deterministic K-state parity predictor makes at least
  log D log log D / 100000 errors eventually as
  D=N/(K+1+ceil(log p)) tends to infinity. For escaping odd
  p, J_I of F(exp(-1/N)z), or F_R with N the exit date,
  is >>_I log N log log N eventually. For N_j=2^(2^j),
  sum_(j>=2) 2^(-j) J_I(F(exp(-1/N_j)z))/j^2 is finite
  iff p has bounded orbit.
  (b) For measurable E of measure e>0, n=floor(log X),
  R>=X^3 and X/2<p<=X, J_E(F_R)>2^(-24-32/e)n off the
  power-saving exception set in (8) of the proof, even
  with arbitrary common continuation per date-n endpoint
  multiplied by z^n w_n.
  (c) On odd p<=X each of the following has mean tending
  to the escape density, for uniform and harmonic means.
  At R>=X^10 use the finite-exit indicator times
  min(1,J_E(F_R)/sqrt(log X)). At R>=2^X use
  min(1,J_I(F_R)/(log X sqrt(log log X))). At R>=X^10 for
  I containing 1 use the indicator that J_I(F_R) exceeds
  ((m(I)+1)/(4 gamma)+exp(-336)/4) log p, gamma=1-log(3)/2.
  Also use min(1,U_I J_I(sum psi(i/ceil(log X)) w_i b_i z^i))
  with psi trapezoidal on [9,10,40,41], U_I as in Section 4.
  The record prefix in Section 6.1 has weak energy limit
  (m+delta_1)/(4 gamma) after division by log p in density.
  (d) For S the odd return with gap g, D_+ e_x=3/2^g e_(Sx).
  Sum squared rows of D_+^n at y=-m mod 3^n with weights
  m^(-16) on positive odd labels m, generating in u^n.
  The result has expansion (15) with summable errors and
  amplitudes and exactly ten poles in abs(u)<(60002/60003)^2.
  The fixed mask of Section 8 retains all reflected phases.
  For offsets -1,1,5,7,17 and powers -1,0,1 the measurements
  of Section 9 equal the weighted cycle fractions (17) plus
  an entire error. In the expanding and neutral cases the
  unit circle is a meromorphic natural boundary iff infinitely
  many selected cycles exist. [map: shortcut T and odd returns]
status: proved
tier: 0
depends_on: [L13778, L15327]
created: 2026-12-27T06:32:15Z
updated: 2026-12-27T06:38:41Z
---

# theory/models_computation/tao_power_rate/L16001_arc_energies

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16001_arc_energies/_proof|_proof]]: Compress long prediction runs into rational vectors, then
compare their valuations. Localize the parity series and
count the prefixes sharing an endpoint. Select inverse
rows to recover all cycle phases.

[[theory/models_computation/tao_power_rate/L16001_arc_energies/evidence/_index|evidence/]]: Check arc minorants, lag and record identities, edited paths,
reflected first hits, cyclic inverses and masked positive rows.

***

**Every escaping orbit would have large energy on every open
arc.** A second test observes just a segment of length proportional
to the number of bits of the starting bound. Its average tends to
the density of escaping starts.

## Statement

Let $T$ halve even integers and send odd $x$ to $(3x+1)/2$.
Write $\log=\log_2$, $b_i=T^ip\bmod2$ and
$$
 w_i=\prod_{j<i:\ b_j=1}\frac{3T^jp}{3T^jp+1},\qquad
 F_p(z)=\sum_{i\ge0}w_i b_i z^i,\qquad
 J_E(P)=\int_E|P|^2\,dm,
$$
where $p$ is a positive integer and $m$ is normalized length
on the unit circle. Stop strictly before the first odd site
above $R$ for $F_{p,R}$. When no exit occurs the orbit is
bounded and the series converges on the circle. Below $I$ is
a nonempty open arc, $E$ a measurable set of measure $e>0$.
All equation numbers refer to the [proof](_proof.md).

**(a) Individual starts.** Assume the quantitative Subspace
Theorem specified under Standing. A deterministic predictor
has $K$ states, a bit prediction per state and an update from
the state and the observed bit. On dates $0,\ldots,N-1$, with
the sites through date $N$ distinct, (1) bounds its error count
below. In particular the count is at least
$$
 10^{-5}\log D\log\log D,\qquad
 D=N/(K+1+\lceil\log p\rceil)
$$
for all sufficiently large $D$. For odd $p\le R$, use either
$F_{p,R}$ at a finite exit date $N$ or $F_p(\exp(-1/N)z)$ at
any positive integral $N$ on escape. Then
$$
 J_I\gg_I\log N\log\log N
$$
for large $N$ uniformly when $1+\lceil\log p\rceil\le\sqrt N$.
For fixed escaping $p$ this gives at exits
$J_I\gg_I\log\log R\,\log\log\log R$. The radial bound
precludes meromorphic continuation through any arc. At either
$r_j=\exp(-1/N_j)$ or $r_j=1-1/(2N_j)$ with $N_j=2^{2^j}$,
$$
 \sum_{j\ge2}\frac{J_I(F_p(r_j z))}{2^j j^2}<\infty
 \quad\Longleftrightarrow\quad p\text{ has bounded orbit}.
$$
Equation (7) and the conditions following it give a sufficient
test on sets without an interval using the lag correlations
of a single path.

**(b) Varying starts.** Let $n=\lfloor\log X\rfloor$ and
$c_e=2^{-24-32/e}$. For $R\ge X^3$, among integers
$X/2<p\le X$, the inequality $J_E(F_{p,R})>c_e n$ holds
for large $X$ with at most
$$
 4(99/50)^n+6(199/100)^n+2^{n+1}\exp(-c_e n)
$$
exceptions. After the first $n$ coefficients one may instead
append $z^nw_n H_{T^np}$ with any $H_y\in L^2(E)$ fixed
per endpoint. The exceptions can depend on this choice.

**(c) Means.** Let $\rho$ be the natural density of escaping
starts and $\gamma=1-(\log 3)/2$. Each of these observations
on odd $p\le X$ has mean tending to $\rho$, uniformly for the
indicated cuts. Use either equal weights or weights proportional
to $1/p$.

* At $R\ge X^{10}$ use the exit indicator times
  $\min(1,J_E(F_{p,R})/\sqrt{\log X})$.
* At $R\ge2^X$ use
  $\min(1,J_I(F_{p,R})/(\log X\sqrt{\log\log X}))$,
  assuming the input in (a).
* At $R\ge X^{10}$, for $1\in I$, take the indicator of
  $J_I(F_{p,R})>((m(I)+1)/(4\gamma)+\exp(-336)/4)\log p$.
* Set $n=\lceil\log X\rceil$. Take
  $\min(1,U J_I(\sum_i\psi(i/n)w_i b_i z^i))$ with the
  constant $U$ constructed in Section 4. The continuous
  piecewise linear $\psi$ vanishes off $[9,41]$, equals one
  on $[10,40]$ and is linear on the two transitions.

The third test uses a transient limit. For $p>256$ maximize
$7t/8-(\log 3)\sum_{i<t}b_i$ through first entry into
$[1,256]$, allowing all dates if absent. For the prefix $P_p$
strictly before this maximum, $|P_p|^2dm/\log p$ tends weakly
in density to $(dm+\delta_1)/(4\gamma)$, also in logarithmic
density. The same holds on bounded starts for the whole
$F_{p,R}$ at $R\ge X^{10}$, with the error convention of (11).

**(d) Inverse rows.** On positive odd integers let $g=v_2(3x+1)$,
$Sx=(3x+1)/2^g$ and $D_+e_x=3\cdot2^{-g}e_{Sx}$. For each
positive odd label $m$ take the squared row norm of $D_+^n$
at $y\equiv-m\bmod 3^n$, sum with weights $m^{-16}$ and
generate in $u^n$ for $n\ge0$. This function has expansion (15)
in the disk, with absolutely summable transient coefficients
and phase amplitudes. Its poles in $|u|<(60002/60003)^2$
are the ten simple roots of
$$
 u=4/9,\qquad u^2=(8/9)^2,\qquad u^7=(2048/2187)^2.
$$
For each $m$ let $M$ be the least power of three above
$2^{800}m^2$. Strengthen the row condition to modulus $3^n M$
and keep input columns $x\equiv-m\bmod M$. The poles in the
open disk are then exactly all phases $s_C^2u^l=1$ for positive
odd cycles of the reflected rule $3x-1$, with all powers of two
removed. Here $l$ is primitive odd length and $s_C=3^l/2^G$
for total shortcut duration $G$.

For $c=-1,1,5,7,17$, $\sigma=-1,0,1$, $n\ge1$, instead use
$M=3^{n^2+10n}$, $cy\equiv m\bmod 3^n M$, $cx\equiv m\bmod M$.
Retain delays $G\le5n$ and raise each nonzero squared entry
to power $\sigma$ before the weighted sum. Use zero constant
term. One may restrict labels to those coprime to $c$ or
omit 1 for $c=1$. The result differs by an entire function
from
$$
 \sum_C\left(\sum_{m\in C\ {\rm selected}}m^{-16}\right)
 \frac{s_C^{2\sigma}u^l}{1-s_C^{2\sigma}u^l}
$$
over primitive positive odd cycles for $3x+c$ with powers
of two removed. For $\sigma=-\operatorname{sgn} c$ all
selected roots are genuine simple poles with residues (18).
For this choice and for $\sigma=0$ the unit circle is a
meromorphic natural boundary exactly when infinitely many
selected cycles exist.

## What it says

Even a bounded path can have substantial energy while descending.
The tapered test waits long enough to remove that initial energy.
The inverse measurements use actual positive rows. Changing the
congruences changes which auxiliary cycles they detect.

## What it does not give

The mean limits do not prove $\rho=0$. The measurable-set
estimate for varying starts does not hold by this proof for
each fixed escape. For unrestricted reflected rows outside
the ten-pole region, nonreal phases may cancel. The scalar
continuations give no operator inversion inside the spectrum.

## What was on file and what is new

[[theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_index|L15090]]
gives a divergent ratio of errors to $\log D$ for shortcut
parities. Part (a) makes the gain explicit with a factor
$\log\log D$.
[[theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit/_index|L14153]]
uses the sites themselves as coefficients. Here odd departures
are weighted by the loss accumulated before each date.
[[theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_index|L15320]]
studies means of the limiting product on escape. Here the
observations are local circle integrals. The internal comparison
covered the prediction, orbit-series, density and reflected-row
entries, including the first-visit series in
[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|L15547]].

## Standing

Proved at tier 0. The argument comes from *Quantitative parity
prediction, density of escape and reflected cycle poles*.
The original writer and first referee models are unconfirmed.
Two separate nonauthor GPT-6.3 Astra readings covered prediction
and means, and the controls and poles, respectively. The proofs
here derive the claims from the stated inputs, extend the state
count to varying machines and use strict visits to bound the record prefixes. No independent verification
of the assembled statement is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(b)]]
supplies natural density for invariant sets.
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327(a,b)]]
supplies positivity and the strict-visit upper bound at offset
one. For (a) and the second mean in (c),
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse and Ferretti, Theorem 3.1]]
bounds the number of proper subspaces in dimension $d$ over
the rationals with $d+1$ forms, coefficient heights and degrees
one, at infinity, two and three, with excess $1/32$. The
library records the hypotheses, cutoff and count on journal
pages 523 to 524. The proof of the external theorem is assumed.

## How to verify

Read the [proof](_proof.md) and the
[evidence notes](evidence/_index.md). From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16001_arc_energies/evidence/main.py
~~~

## Roadmap

A vanishing tapered mean would settle
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
Entireness for $c=1$, $\sigma=-1$ with 1 omitted would settle
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
Both remain open.
