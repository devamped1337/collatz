---
name: theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws
desc: |
  Under a mixed Fourier limit in a shrinking band and a square
  energy bound, the difference law has no positive lower bound
  on any arc. Its absolute Fourier sums grow at least as a double
  logarithm. Even with rapid logarithmic decay the obstruction
  persists for two factors and disappears for three.
tags: []
sources: []
id: L15559
statement: |
  On R/Z let A,B be finite positive measures of masses p,q>0,
  nu=A*reflection(B), c_k=nu-hat(k), Fourier kernel exp(-2 pi i k x).
  Fix irrational theta and a>0, put E(t)=erfc(a abs(t)), D its
  real-line Fourier transform, and use <x> in [-1/2,1/2) modulo one.
  Assume sum_(abs(k)<=K) (abs(A-hat(k))^2+abs(B-hat(k))^2)
  =O(sqrt(ln K)) as K grows. For every smooth real even compactly
  supported phi on R assume as real H tends to infinity that
  sum_(0<abs(k)<=2^H) c_k phi(sqrt(H)<k theta>) tends to
  -pq integral phi(w) D(w) dw. For the Fejer kernel with
  coefficients max(1-abs(k)/N,0), N=floor(2^H), the mean
  of its convolution with nu at n theta for abs(n)<=d sqrt(H)
  has limsup O_a(pq d) for every sufficiently small fixed d>0.
  No nonempty open arc admits a positive constant lower bound
  for nu relative to length. The liminf of sum_(1<=abs(k)<=K)
  abs(c_k) divided by ln ln K is at least 4pq/pi^(3/2) times
  sup_(v>0) exp(-v^2) integral_0^v exp(s^2) ds, greater than 19pq/50.
  If B-hat(k)=O_M(ln(2+abs(k))^(-M)) for every M>0, then
  sum_k ln(2+abs(k))^M abs(c_k)^2 is finite for every M>0
  and nu has an L^2 density of essential infimum zero on each
  open arc. For any nonzero finite positive measure C with
  C-hat(k)=O(ln(2+abs(k))^(-s)) for some s>1/2, nu*C has
  absolutely summable Fourier coefficients and a nonzero
  continuous density. [map: circle phases]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T11:58:54Z
updated: 2026-12-26T12:03:45Z
---

# theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/_proof|_proof]]: Average sharp sums at their own logarithmic scales and
periodize a smooth test. Use two signs on adjacent bands
to recover a lower bound involving Dawson's integral.

[[theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/evidence/_index|evidence/]]: Check the Fejér weights, reflection, and polarization on
four points. Compare a signed shell with a difference of
band sums and verify a rational bound for the constant.

***

**Under the mixed band and energy estimates, even rapid
logarithmic decay gives a difference density with no positive
lower bound on any arc. A third factor with enough decay gives
a continuous density.**

## Statement

Use the circle $\mathbb T=\mathbb R/\mathbb Z$ with length of
total mass one. Put $e(x)=\exp(2\pi i x)$, use $e(-kx)$ in Fourier
transforms, and let $\langle x\rangle$ denote reduction to
$[-1/2,1/2)$. Take finite positive measures $A,B$ of masses $p,q>0$.
Write $\widetilde B$ for reflection in zero and put
$$
 \nu=A*\widetilde B,\qquad c_k=\widehat\nu(k)
       =\widehat A(k)\overline{\widehat B(k)} .
$$
Fix irrational $\theta$ and $a>0$. Write
$$
 E(t)=\operatorname{erfc}(a|t|)
     =\frac2{\sqrt\pi}\int_{a|t|}^{\infty}\exp(-s^2)\,ds,
 \qquad D(w)=\int_{\mathbb R}E(t)e(-wt)\,dt .
$$
Assume the energy estimate
$$
 \sum_{|k|\le K}\big(|\widehat A(k)|^2+|\widehat B(k)|^2\big)
       \ll \sqrt{\ln K}\qquad(K\ge2)                              \tag{1}
$$
and the following mixed limit for every real even smooth
compactly supported test $\Phi$ on $\mathbb R$. As real $H\to\infty$,
$$
 \sum_{0<|k|\le2^H} c_k\Phi(\sqrt H\langle k\theta\rangle)
      \longrightarrow -pq\int_{\mathbb R}\Phi(w)D(w)\,dw.          \tag{2}
$$

Put $N=\lfloor 2^H\rfloor$ and let $K_N$ be the Fejér kernel
with coefficients $(1-|k|/N)_+$. For every sufficiently small
fixed $\delta>0$,
$$
 \limsup_{H\to\infty}
 \frac{\sum_{|n|\le\delta\sqrt H}(K_N*\nu)(n\theta)}
      {2\lfloor\delta\sqrt H\rfloor+1}
 \ll_a pq\delta .                                                 \tag{3}
$$
Thus $\nu$ dominates no positive constant times length on any
nonempty open arc. Also, with Dawson's integral
$\mathcal D(v)=\exp(-v^2)\int_0^v\exp(s^2)\,ds$,
$$
 \liminf_{K\to\infty}
 \frac{\sum_{1\le |k|\le K}|c_k|}{\ln\ln K}
 \ \ge\ \frac{4pq}{\pi^{3/2}}\sup_{v>0}\mathcal D(v)
 \ >\ \frac{19}{50}pq .                                          \tag{4}
$$

If $|\widehat B(k)|\ll_M(\ln(2+|k|))^{-M}$ for each $M>0$,
then
$$
 \sum_k(\ln(2+|k|))^M |c_k|^2<\infty\qquad(M>0).
$$
In this case $\nu$ has an $L^2$ density with essential infimum
zero on every nonempty open arc.

For a third nonzero finite positive measure $C$ satisfying
$|\widehat C(k)|\ll(\ln(2+|k|))^{-s}$ for some $s>1/2$,
$\nu*C$ has absolutely summable Fourier coefficients and a
nonzero continuous density. This last conclusion uses (1)
alone of the assumptions on $A,B$.

## What it says

For the positive shortcut $T(2n)=n,\ T(2n+1)=3n+2$, let
$\theta=\log_2 3$, $\gamma=1-\theta/2$, and $a=\gamma^{3/2}$.
Let $\mathcal H$ consist of the positive $z$ for which
$2^{l/16}T^l z$ is minimal at $l=0$ over the nonnegative integers.
Fix a finite set $F$ of positive integers, possibly empty.
Stop at the first visit to $\mathcal H\cup F$. Write $t,z,j$
for the time, site, and number of earlier odd departures from $x$.
This is a finite stop. Indeed $2^{l/16}T^l x$ tends to infinity
and a minimizing date puts the orbit in $\mathcal H$.

For disjoint sets of stop sites $U,V$, give each $1\le x\le X$
weight $1/X$ at
$$
 (\log_2 x-t+\theta j)\bmod 1
$$
in the measure indexed by its set, discarding other starts.
Assume these two measures converge weakly to $A,B$ of positive
masses. Under (1) and (2) the pair conclusions apply to the convolution
of the first law with the reflected second law. The extra decay
assumption gives $L^2$ regularity. Section 5 of the proof gives
sufficient estimates on separate labels and logarithmic marks.

In particular take $F$ empty and separate the sites whose orbits
meet a fixed path missing one from all other sites. Meetings allow
unequal dates, and this membership is unchanged on stopping.
If both limiting masses are positive and (1) and (2) hold,
either a nonzero continuous nonnegative minorant or an absolute
Fourier sum of order $o(\ln\ln K)$ along a subsequence would
give a contradiction. A nonzero continuous density after adding
a third independent phase is consistent with all these estimates.

## What it does not give

The two analytic inputs and the decay of the individual phase
laws remain hypotheses in the application. No individual estimate
at a fixed multiple of $\theta$ follows from the averaging argument.
The essential infimum statement does not imply a gap in the support.
The argument gives neither a contradiction for a path missing one
nor an example of such a path.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
bounds the lengths of small neighborhoods for first-visit marks.
[[theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_index|L14313]]
compares Hausdorff measure on a single target's closed set of
marks with its visitor law. The question here concerns the density
of a difference of logarithmic phases. The negative mixed term in
(2) gives both the obstruction on every arc and the double
logarithm in (4).

**The search behind "new".** On 2026-12-26 the search covered
the ledger, theory, research, library, and pending pages for
terminal phase, first-visit mark, phase law, mixed band, essential
infimum, Fejér kernel, Dawson, and the complementary error function
in the band formula. There was no external literature search
or priority assessment.

## Standing

Recorded at tier 0. An Astra writer supplied the argument for
two disjoint sets of terminal labels. An Astra reader independent
of that writer and the card author read and checked the argument.
The Astra card author read the full phase argument and derived
the result for general measures, including the passage from one
smooth mixed limit to the Fejér weights and to signed tests on
successive bands. A separate Astra reader checked the constants
and proposed the rational comparison in (4) and the third-factor
decay threshold. No independent verification record is filed.

**Dependency roles.** There are no earlier claim inputs. The two
comparisons above were read at statement level. The proof assumes
(1) and (2) explicitly and derives the consequences of the stated
decay estimates. It supplies no proof of those inputs for terminal
labels.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/_proof|proof]]
check the scale in the Fejér average, the zero frequency in the
periodization, and the use of both signs at each new frequency
cutoff. The [[theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/evidence/_index|finite checks]]
cover the triangular weights, signed band differences, and
constant in (4).

## Roadmap

To use this obstruction against a second component one still
needs estimates for its particular labels. One possible target is
a continuous nonnegative minorant of the difference measure with
positive integral, using the exact shortcut equation at every site.
