---
name: theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases
desc: |
  A fixed distribution of stopped phases and a geometric
  sample at powers of 4/3 have a joint Fourier limit in a
  shrinking band. The correlation is explicit. The formula
  allows positive variance for an invariant.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)."
id: L15453
statement: |
  Assume the finite-place rational Subspace Theorem over Q at
  infinity, 2 and 3. Use T(2u)=u, T(2u+1)=3u+2 on positive
  integers, theta=log_2 3, gamma=1-theta/2, Delta=2 gamma.
  Fix finite F, possibly empty. Stop at the first visit to F
  or a site minimizing its own 2^(l/16) T^l at l=0. Write t,z,j
  for the stop time, site, and preceding odd count from x.
  Fix integers A,B,C,D with AD-BC=1, L=A+B theta>0, rho=C+D theta,
  alpha=rho/L, a=gamma^(3/2)/L, C2=2/(a sqrt(pi)). Write e(s)
  for exp(2 pi i s), <s> for reduction to [-1/2,1/2), and use
  Fourier kernel e(-ks). For bounded complex f on stop sites,
  let lambda_f be the weak limit of X^(-1) sum_(x<=X) f(z)
  times unit mass at (log_2 x - t + theta j)/L mod one.
  Let S_f be its transform, p_z the limiting stop probabilities,
  m_f,V_f the mean and variance under p.
  For fixed M and bounded f,g uniformly in integral
  |r|<=M sqrt(log_2 K), as K tends to infinity,
  sum_(|k|<=K) S_f(k) conj(S_g(k)) e(-rk alpha) / sqrt(log_2 K)
  equals [r=0] C2 sum_z p_z f(z) conj(g(z)) plus o(1).
  Put w=sqrt(H)<k alpha>, E_a(t)=erfc(a|t|). For fixed u>0
  as H tends to infinity, the masses |S_f(k)|^2 at w for
  0<|k|<=2^(uH) converge vaguely on R to density
  sqrt(u) (C2 V_f + |m_f|^2 (C2 - Ehat_a(sqrt(u) w))).
  Now take F empty, L=Delta, rho=1, H=N Delta for integer N,
  and f the restriction of a bounded real exact T-invariant
  with m_f=0. Put M_H(k)=integral_0^1 f(floor((4/3)^(N+x)))
  e(-kx) dx, v(k)=(S_f(k),M_H(k)) as column, u=log_2|k|/H.
  The sum over k nonzero of masses v(k) v(k)^* at (u,w)
  converges vaguely on 0<u<1, w real to density
  C2 V_f/(2 sqrt(u)) times the matrix with diagonal 1,P^2
  and off-diagonal entries P R(sqrt(Z u)), where Z=pi^2 w^2/gamma,
  P=exp(-2 Z(1-u)), R(z)=exp(-z^2) Daw'(z) where Daw is Dawson's
  integral. This includes cumulative limits for 0<|k|<=2^(u0 H)
  for each fixed 0<u0<=1 with compact continuous tests in w.
  At u0=1 the limiting sum of |M_H-S_f|^2 over |w|<=epsilon is
  4 pi^2 C2 V_f epsilon^3/(3 gamma)+O(V_f epsilon^5) as epsilon
  decreases to zero. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14130, L14135, L15452]
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/_proof|_proof]]: Unfold the band test before comparing two inputs. Separate
surviving labels and pass a sharp cutoff through a projected
recurrence at nearby heights.

[[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/evidence/_index|evidence/]]: Check the sign and count shifts on a finite circle. Compare
contact moments with Taylor coefficients of the joint density.

[[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/joint|joint]]: Track the two centered counts up to Brownian contact.
Compute the mixed kernel and propagate the geometric row
to each earlier height with an absolute second-norm bound.

***

**Near resonance the fixed terminal phase and the geometric
sample have the same leading Fourier energy. Their difference
has an explicit cubic term in the band width.**

## Statement

Assume the finite-place rational Subspace Theorem over
$\mathbb Q$ at $\infty,2,3$. Write $T(2u)=u,\ T(2u+1)=3u+2$
on the positive integers and set
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 \Delta=2\gamma=\log_2(4/3).
$$
Let $\mathcal H$ consist of those $z$ at which
$2^{l/16}T^l z$ has its minimum over $l\ge0$ at zero.
Fix a finite set $F$ of positive integers, possibly empty.
From $x$ stop at the first visit to $\mathcal H\cup F$.
Write $t,z,j$ for the stop time, site, and preceding odd
count. Fix integers $A,B,C,D$ with $AD-BC=1$. Put
$$
 L=A+B\theta>0,\quad \rho=C+D\theta,\quad
 \alpha=\rho/L,\quad a=\gamma^{3/2}/L,\quad C_2=2/(a\sqrt\pi).
$$
Use $e(s)=\exp(2\pi i s)$, Fourier kernel $e(-ks)$, and
$\langle s\rangle$ for the representative in $[-1/2,1/2)$.

**Fixed phase law.** For bounded complex $f$ on the stop sites
use the weak limit and its Fourier coefficients
$$
 \lambda_f=\lim_{X\to\infty}\frac1X\sum_{x\le X} f(z)
   \delta_{\{(\log_2 x-t+\theta j)/L\}},\qquad
 S_f(k)=\widehat\lambda_f(k).
$$
Write $p_z$ for the limiting probability of stop $z$ and
$m_f=\sum_z p_z f(z)$, $V_f=\sum_z p_z |f(z)-m_f|^2$.
These laws are constructed in the
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows|two-clock comparison of L15452]]. With $Q=Aj+Bt$
the phase is $\{\log_2 x/L+\alpha Q\}$.
For fixed $M$ and fixed bounded $f,g$, uniformly over
integral $|r|\le M\sqrt{\log_2 K}$ as $K\to\infty$,
$$
 \frac1{\sqrt{\log_2 K}}\sum_{|k|\le K}
      S_f(k)\overline{S_g(k)}e(-rk\alpha)
   =\mathbf1_{r=0} C_2\sum_z p_z f(z)\overline{g(z)}+o(1).
$$
For $H\to\infty$ write
$$
 w=\sqrt H\langle k\alpha\rangle,\qquad
 E_a(t)=\frac{2}{\sqrt\pi}\int_{a|t|}^\infty e^{-s^2}\,ds .
$$
For each fixed $u>0$ the following limit is vague on the real line.
$$
 \sum_{0<|k|\le2^{uH}} |S_f(k)|^2\,\delta_w
 \ \longrightarrow\
 \sqrt u\,\big[C_2 V_f+|m_f|^2(C_2-\widehat E_a(\sqrt u\,w))\big]\,dw .
$$

**Joint law with the geometric sample.** Take $F=\varnothing$,
$L=\Delta$, $\rho=1$, so $Q=2j-t$ and $C_2=4/\sqrt{\pi\gamma}$.
Use the restriction of a bounded real $f$ satisfying
$f(Tx)=f(x)$ at every positive integer, with $m_f=0$.
For $H=N\Delta$ and positive integers $N\to\infty$ put
$$
 M_H(k)=\int_0^1 f(\lfloor(4/3)^{N+x}\rfloor)e(-kx)\,dx,\qquad
 v(k)=\binom{S_f(k)}{M_H(k)},\qquad u=\frac{\log_2|k|}{H}.
$$
Set
$$
 \begin{aligned}
 \mathcal D(z)&=e^{-z^2}\int_0^z e^{s^2}\,ds,\qquad
 R(z)=e^{-z^2}\mathcal D'(z),\\
 \zeta&=\pi^2w^2/\gamma,\qquad P(u,w)=e^{-2\zeta(1-u)} .
 \end{aligned}
$$
Vaguely on $0<u<1$ and $w\in\mathbb R$, with $*$ denoting
conjugate transpose,
$$
 \sum_{k\ne0}v(k)v(k)^*\,\delta_{(u,w)}
 \ \longrightarrow\
 \frac{C_2 V_f}{2\sqrt u}
 \begin{pmatrix}
   1 & P R(\sqrt{\zeta u})\\
   P R(\sqrt{\zeta u}) & P^2
 \end{pmatrix}\,du\,dw .
$$
The cumulative version holds through $0<|k|\le2^{u_0H}$ for
every fixed $0<u_0\le1$ against compactly supported continuous
tests in $w$, integrating the density over $0<u\le u_0$.
In particular, as $\epsilon\downarrow0$,
$$
 \lim_{N\to\infty}
 \sum_{\substack{0<|k|\le2^H\\|w|\le\epsilon}}
                    |M_H(k)-S_f(k)|^2
  =\frac{4\pi^2 C_2 V_f}{3\gamma}\epsilon^3+O(V_f\epsilon^5).
$$

## What it says

For centered weights the fixed band density is constant in $w$.
Subtracting cutoffs gives density $C_2 V_f/(2\sqrt u)$ in
$(u,w)$ for all $u>0$. For the invariant in the joint law
both diagonal masses through $u=1$ in $|w|\le\epsilon$ are
$2\epsilon C_2V_f+O(V_f\epsilon^3)$. The correlation comes from
the position at Brownian contact and the common path after it.
Its modulus is strictly below one at $w\ne0$ if $V_f>0$.

For instance suppose $m$ is the least positive start missing
one. Let $\mathcal C$ be its component, grouping paths meeting
at possibly unequal dates. By minimality $m$ is odd. The first
minimum from $Tm$ lies in $\mathcal C$, is prime to three,
and is at most $Tm\le2m$. Thus the component has density
$p\gg1/m$ by L14130, while $1-p\ge p_1>0$. For the invariant
$\mathbf1_{\mathcal C}-p$ the coefficient of $\sqrt{\log_2 K}$
in the untwisted energy is $C_2p(1-p)\gg_L 1/m$. Only the
nonzero twists have vanishing normalized energy in the stated
range. This applies whether the component escapes or reaches
a different cycle.

## What it does not give

The band test is fixed as $H\to\infty$. The small-width
expansion takes a second limit. There is no claim of a
bound at an individual resonant frequency or of vanishing
variance. The joint formula uses exact invariance and centering.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles/_index|L15313]]
gives geometric profiles at the same ratio.
[[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_index|L15318]]
gives covariance after observing a binary prefix.
[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105]]
uses Mellin rows of a ternary law. Here the fixed distribution
of stopped phases is compared directly with the geometric
sample at each logarithmic frequency scale, including their
mixed Fourier product.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for Mellin rows, geometric
samples, Fourier laws of marks and invariants, terminal phases,
shrinking resonance bands, and Dawson's integral. The geometric
and coalescence estimates in the paper were also compared.
No literature priority is claimed.

## Standing

Proved on the stated hypothesis at tier 0, recorded by Plasma AI.
The statement and argument come from Astra working notes on
terminal corrections. A separate Astra reader checked the fixed
and joint band arguments, including propagation. This reader was
independent of the source writer and the Astra card author.
The card author derived the unfolding, the passage from rows
to fixed coefficients, the Brownian kernels, and the propagation
argument. The earlier inputs below and the paper's separated
scales and coalescing rows estimates were read as stated without
deriving their proofs. No verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]], in particular the supporting proofs of
its equations (2)–(11), gives the count-preserving restart,
the moment limits, the shifted bound, and the projected recurrence.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls displacements in the cutoff and height shifts.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the invariant density and head mass for the least-miss
application.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes the odd congruence for the invariant row.

The pair restart in `paper/parts/p02_two_starts/pair_law.tex`
uses T1(b) and T2 through `tracks_restart`.

The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|form of the Subspace Theorem on p. 741 of Corvaja and Zannier]]
enters the progression step of L15452. The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|form in Evertse and Ferretti (1.1)]]
enters the separation of the surviving rows. Both use fixed systems of independent rational forms
at $\infty,2,3$ in fixed dimension at least two with arbitrary
fixed positive saving. The library checked the statements
against the print and takes the theorem without proof.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/_proof|fixed measure argument]] and
[[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/joint|joint calculation]]. Check the shift sign,
the subtraction of mode zero, and the use of an absolute
$o(1)$ error on the shrinking band. Run the
[[theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/evidence/_index|kernel checks]].

## Roadmap

An estimate forcing either diagonal mass to vanish on any
fixed interior rectangle of positive area would force $V_f=0$
for that invariant. The joint formula itself leaves this
question open. For the component of a least miss, this is
related to the [[research/kills_and_linear_floor/open_leads|cycle and divergence tests]].
