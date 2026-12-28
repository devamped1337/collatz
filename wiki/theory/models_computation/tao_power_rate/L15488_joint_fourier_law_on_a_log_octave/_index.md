---
name: theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave
desc: |
  The Fourier energy of a mark on a logarithmic octave has
  an arcsine law in the logarithmic frequency scale. Given
  that scale, the signed displacement from resonance is
  Gaussian in the limit. Every interior rectangle tests
  the variance, which remains undetermined for the basin
  of one.
tags: []
sources: []
id: L15488
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on positive integers. Let
  f be bounded real with f(Tx)=f(x) except at finitely many
  positive x. Write V=d(f^2)-d(f)^2 using natural means.
  Set theta=log_2 3, gamma=1-theta/2 and a=gamma^(3/2).
  Let r(y) in [-1/2,1/2) be congruent to y modulo one.
  For positive integers h and integers k put
  c_h(k)=integral_0^1 f(floor(2^(h+u))) exp(-2 pi i k u) du.
  As h tends to infinity, the sum over nonzero k of masses
  |c_h(k)|^2 at (log_2|k|/h, sqrt(h) r(k theta)) converges
  weakly on R^2 to the finite measure with density
  V exp(-pi^2 (1-b)t^2/a^2)/(a sqrt(pi b)) at (b,t)
  for 0<b<1 and zero elsewhere. Its first marginal has
  density V/(pi sqrt(b(1-b))) on (0,1). Its second has
  density V times the Fourier transform at t of erfc(a|z|),
  with kernel exp(-2 pi i t z). For f indicating a visit to
  one, fix any bounded open rectangle of positive area in
  (0,1) x R. Every positive start reaches one iff the masses
  of this rectangle tend to zero along some subsequence.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14133]
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/_proof|_proof]]: Smooth the octave, then apply extra steps on the rotated
piece to cancel its power of two. Two independent binomial
counts give a normal shift of a common-argument kernel.
Its transform determines the energy below a frequency cutoff.

[[theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/evidence/_index|evidence/]]: Compare the two independent counts with a single binomial,
check the Fourier transform by its moments, and compute the
same smoothed correlation from interval integrals and from
the coefficients of the mark of visiting five.

***

**The Fourier energy has a joint limiting law in frequency
size and signed displacement from resonance.**

## Statement

Use $T(2x)=x$ and $T(2x+1)=3x+2$ on the positive integers.
Let $f$ be bounded and real with $f(Tx)=f(x)$ except at
finitely many positive integers. Call such a function a mark.
Write
$$
 d(f)=\lim_{X\to\infty}\frac1X\sum_{1\le x\le X}f(x),\qquad
 V=d(f^2)-d(f)^2,\qquad
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad a=\gamma^{3/2}.
$$
Both means exist. Use $e(y)=\exp(2\pi i y)$ and let
$\langle y\rangle\in[-1/2,1/2)$ represent $y$ modulo one.
For positive integers $h$ put
$$
 c_h(k)=\int_0^1 f(\lfloor 2^{h+u}\rfloor)e(-ku)\,du,\qquad
 \mu_h=\sum_{k\in\mathbb Z\setminus\{0\}} |c_h(k)|^2
   \delta_{(\log_2|k|/h,\ \sqrt h\langle k\theta\rangle)} .
$$
As $h\to\infty$, $\mu_h$ converges weakly as a finite measure
on $\mathbb R^2$ to the measure supported on the closed strip
$0\le b\le1$ with density
$$
 \frac{V}{a\sqrt{\pi b}}
       \exp\!\left(-\frac{\pi^2(1-b)t^2}{a^2}\right),
 \qquad 0<b<1,\quad t\in\mathbb R.                         \tag{1}
$$
The boundary has zero mass. The first marginal has density
$V/(\pi\sqrt{b(1-b)})$ on $(0,1)$. For the second marginal,
set $E(z)=\operatorname{erfc}(a|z|)$, where
$\operatorname{erfc}(y)=2\int_y^\infty e^{-x^2}\,dx/\sqrt\pi$.
The density is $V\widehat E(t)$ with Fourier kernel $e(-tz)$.

Take $f$ to indicate a visit to one, allowing time zero.
Fix any bounded open rectangle $R$ of positive area inside
$(0,1)\times\mathbb R$. Every positive integer reaches one
if and only if $\mu_h(R)\to0$ along some subsequence.

## What it says

When $V>0$, normalize the limit by $V$. Given the frequency
exponent $b$, the second coordinate is centered normal with
variance $a^2/(2\pi^2(1-b))$. Thus a band with
$0<b_0<\log_2|k|/h<b_1<1$ carries positive limiting energy
even after restricting $k\theta$ modulo one to an interval
of the form $(t_0,t_1)/\sqrt h$ for any fixed $t_0<t_1$.

## What it does not give

The limit gives no rate for shrinking rectangles, no lower
bound at a prescribed frequency, and no estimate forcing
the variance of the basin indicator to vanish.

## What was on file and what is new

The [[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_proof|frequency calculation of L14560]]
gives an arcsine marginal for the additive Fourier transform
on an integer grid.
[[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_index|L15318]]
computes covariance after observing a binary prefix of
a common multiplier. Here the argument of the mark runs
through a power of two times $2^u$. The proof uses different
numbers of steps for a sample and its rotation to keep the
second coordinate in (1).

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for logarithmic
octaves, geometric samples, Fourier energy, angular frequencies,
rotation marginals, resonance bands, Fejér kernels, arcsine
laws, and two-age covariance. The mark estimates in the
paper were also compared. No external literature search
was made or priority claimed.

## Standing

Proved, tier 0, recorded by Plasma AI. An Astra working
argument gave the joint law for indicators. A separate Astra
reader independently checked that argument and gave a
derivation for marks with finite exceptional sets. The reader
worked separately from the writer and the Astra card author.
The card author read both derivations of the joint law and derived
the proof here by adjusting the two step counts before
removing the smoothing. No verification record is filed.

**Dependency roles.** The proof takes the paper's
`landing_law` (d) for natural moments,
`tracks_labels_and_marks` (3) and `tracks_restart_labels` for
one interval average, `tracks_row_shifts` (2) for the error
of removing cell averages, and `prop_two_marks_one_argument`
for a pair at a common real argument. The statements were
checked in the paper and used without rederiving their proofs.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
supplies positive density of each nonempty invariant set
in the last equivalence.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/_proof|the proof]].
Check the sign of the rotation, the two independent binomial
variables on each piece of the circle, and the scale of the
normal law before Fourier transformation. Run the
[[theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/evidence/_index|finite checks]].

## Roadmap

For the basin of one it would suffice to show that the lower
limit of the mass of $(1/4,1/2)\times(1,2)$ is zero.
