---
name: theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections
desc: |
  The law of the fair real offset at a ternary address has
  an exact Hausdorff density. This includes pointwise limits
  at every positive integer. It gives the gauge of first-visit
  marks, power and Fourier laws, and joint sampling at several
  radii. Phase and neighborhood results use the Subspace Theorem.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)."
id: L15463
statement: |
  Use T(2u)=u,T(2u+1)=3u+2 on positive integers. Put
  theta=log_2 3, gamma=1-theta/2, sigma=1/128,
  C=sqrt(ln 2/gamma), a=gamma^(3/2). Use Hausdorff measure
  by diameters with h(d)=d sqrt(m log_2 log_2(16m)),
  m=1+log_2(1/d) near zero. For reverse bits b_i put
  k_t=sum_(i<=t) b_i, w_t=3^k_t/2^t, Y_t=sum_(i<=t) b_i w_i/3.
  At v in Z_3 close finite offsets Y_t on the real line with
  Y_i=v mod 3^k_i at every date i<=t to get F(v). For independent
  fair bits let Y,V be the real and ternary limits, G_j the date
  of the jth one. For Haar-a.e. v and every positive integer v,
  3^j Pr(Y_(G_j) in du, V=v mod 3^j) tends weakly to the finite
  measure rho_v=C times H^h restricted to F(v), also with Y
  replacing Y_(G_j). The kernels disintegrate Law(Y,V) against
  ternary Haar probability. With strict test w_i<2^(-sigma i)
  at every positive date, through G_j in the probability,
  both limits hold at every v for the strict closure and the
  masses at units are bounded above and below uniformly.
  Put H=log_2(1/e) and g_e=rho([u-e,u+e])/(2e). For every
  strict rho and for unrestricted rho at Haar-a.e. v,
  (H/gamma)^((1-p)/2) int g_e^p du -> 2 mass(rho) Gamma(1+p/2)
  /sqrt(pi) for p>1, and the Fourier energy on [-X,X] divided
  by sqrt(log_2 X) tends to 2 mass(rho)/sqrt(pi gamma)
  with kernel exp(-2 pi i xu). At positive integers the power
  limit holds for unrestricted rho at least for
  1<p<1/H_2((1-sigma)/theta), H_2 binary entropy.
  At a first visit T^t x=y write J_t for odd departures and
  D_y=x 3^J_t/(2^t y). For the closure F of the marks or the
  support of their limiting measure mu, giving each visitor
  x<=X mass 1/X before taking the limit, set g(u)=u ln 2.
  Then H^h restricted to F equals a g mu/sqrt(ln 2). For
  positive y, rho_y equals y times the sum over l>=0 of
  b^l times the image of gamma g mu by u -> y(1-b^l u),
  with only l=0 used at nonperiodic y and b=3^J_P(y)/2^P
  for a target of least period P.
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3 for what follows. The gauge formula holds on images
  by -log_2 modulo any fixed period, with g=1. Also take any
  union A of unbounded components (paths meeting at possibly
  different dates). Use phases -log_2 lim_t x 3^J_t/(2^t T^t x)
  modulo log_2(4/3), their empirical limit mu over A as above,
  g=1 and F the closure using all A or only starts prime to six.
  The same gauge formula holds. For A all unbounded starts it
  also holds on the local divergence set B(S) of L15107.
  For fixed 0<t_1<...<t_d and H tending to infinity let
  r_i=2^(-H t_i), X_i=a g(u) mu([u-r_i,u+r_i])/(2r_i sqrt H).
  In the first-visit line, projected first-visit and escaping
  phase settings, for bounded continuous G, uniformly in y or
  A and intervals or arcs I, int_I G(X) dmu equals mu(I)
  times E G of the radii at t_i of three independent Brownian
  coordinates from zero of variance rate 1/2, plus o(1).
  The integral of G(X) under sqrt(H) du on I within r_1 of F
  equals 2a int_I g dmu /sqrt(pi t_1) times E G of the values
  at t_i of one-dimensional Brownian motion of variance rate
  1/2 absorbed at zero, with initial density at t_1 given by
  2x exp(-x^2/t_1)/t_1 on x>0, plus o(1). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L14135, L14174, L14197, L14316, L15106, L15107, L15452]
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_proof|_proof]]: Construct strict rows on a positive integer lift. Use a
transition estimate and a sharp upper density to recover
Hausdorff measure on every finite list of pieces. Sum over
records, stop at the ones and separate first visits from laps.

[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/evidence/_index|evidence/]]: Compare finite ternary sections with all positive starts
reaching eight targets. Check the record cut and the
conversion from duration to the number of ones.

[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/scales|scales]]: Identify the joint laws from grid transitions and transfer
them to centers sampled by length or by mass. Compute the
smoothed powers, the two-sided Fourier energy and the gauge
of projected and escaping sets.

[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/transitions|transitions]]: Estimate the lengths where a prescribed label succeeds
and a neighboring label fails. A fair pair, a delayed
restart and an interval approximation give an absorbed
heat kernel with a power error uniform over past grid events.

***

**At every positive integer target the real offset law obtained
by fixing more and more ternary digits is an explicit multiple
of Hausdorff measure on the full closed inverse section.**

## Statement

Use $T(2u)=u,\ T(2u+1)=3u+2$ on positive integers. Put
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 \kappa=\gamma\ln2,\quad \sigma=1/128,\quad
 \beta=(1-\sigma)/\theta,\quad a=\gamma^{3/2}.
$$
Use Hausdorff measure $\mathcal H^h$ with ordinary diameters
and, near zero,
$$
 h(d)=d\sqrt{m\log_2\log_2(16m)},\qquad
 m=1+\log_2(1/d),\qquad h(0)=0.
$$

### Ternary sections

For reverse bits $b_i\in\{0,1\}$ put
$$
 k_t=\sum_{i\le t}b_i,\quad w_t=3^{k_t}2^{-t},\quad
 Y_t=\tfrac13\sum_{i\le t} b_i w_i,\quad
 e_t=(1-\sigma)t-\theta k_t.
$$
Use $k_0=Y_0=e_0=0$ and $w_0=1$. At $v\in\mathbb Z_3$
a word is admissible if $Y_t\equiv v\bmod3^{k_t}$ at every
date in the word. Strictness requires also $e_t>0$ for
all positive dates, equivalently $w_t<2^{-\sigma t}$.
Let $F(v)$ be the real closure of the offsets of all finite
admissible words and $F_s(v)$ the strict counterpart.

For independent fair bits write $Y,V$ for the real and
ternary limits of $Y_t$, $G_j$ for the date of the $j$th
one and $m_3$ for ternary Haar probability. At Haar-almost
every $v$, and separately at **every positive integer** $v$,
$$
 3^j\Pr(Y_{G_j}\in du,\ V\equiv v\bmod3^j)
      \ \Longrightarrow\ \rho_v(du)
      =\sqrt{\frac{\ln2}{\gamma}}\,
                       \mathcal H^h\!\restriction_{F(v)}(du). \tag{1}
$$
The measures are finite. The same weak limit holds with
$Y$ replacing $Y_{G_j}$. For every $v\in\mathbb Z_3$
both limits hold with strictness imposed through $G_j$
and $F(v)$ replaced by $F_s(v)$. Denote this strict limit
by $B_v$. Its mass is bounded above and below by positive
absolute constants at every unit and vanishes at nonunits.

The unrestricted kernels disintegrate the joint law against
Haar probability. For Borel $J,C$ on the respective spaces,
$$
            \Pr(Y\in J,V\in C)=\int_C\rho_v(J)\,dm_3(v).    \tag{2}
$$
Thus on almost every occupied section the conditional
probability is normalized Hausdorff measure. Formula (1)
at integers specifies a limit independently of any arbitrary
version of a conditional law on a Haar-null set.

### Power and Fourier laws

For $\rho=B_v$ at any address, or $\rho=\rho_v$ at
Haar-almost every address, let $M=\|\rho\|$,
$H=\log_2(1/\epsilon)$ and
$g_\epsilon^\rho(u)=\rho([u-\epsilon,u+\epsilon])/(2\epsilon)$.
For each fixed real $p>1$,
$$
 (H/\gamma)^{(1-p)/2}\int(g_\epsilon^\rho)^p\,du
      \longrightarrow\frac{2M}{\sqrt\pi}\Gamma(1+p/2).       \tag{3}
$$
For the unrestricted $\rho_y$ at a positive integer $y$,
(3) holds at least for $1<p<1/H_2(\beta)$, where
$H_2(x)=-x\log_2x-(1-x)\log_2(1-x)$.
For every strict section and the unrestricted sections at
Haar-almost every address, with
$\widehat\rho(\xi)=\int e^{-2\pi i\xi u}\,d\rho(u)$,
$$
 \lim_{X\to\infty}\frac{1}{\sqrt{\log_2 X}}
         \int_{-X}^X|\widehat\rho(\xi)|^2\,d\xi
                      =\frac{2M}{\sqrt{\pi\gamma}}.          \tag{4}
$$
The proof gives (3) and (4) also for every fixed finite
list of disjoint word families with strict tails as in
Section 2 of the proof.

### First visits

At the first visit $T^t x=y$ to a positive integer $y$
write $J_t(x)$ for odd departures in the $t$ steps and
$D_y(x)=x3^{J_t(x)}/(2^t y)$. Let $K_y$ be the closure of
these marks, $\mu_y$ the weak limit of the sum of unit atoms
at marks of visitors $x\le X$ divided by $X$, and $K'_y$
its support. Write $\lambda_y(du)=\kappa u\,\mu_y(du)$.
Then on either $F=K_y$ or $K'_y$,
$$
             \mathcal H^h\!\restriction_F
           =\sqrt{\frac{\gamma}{\ln2}}\,\lambda_y
           =\frac{a}{\sqrt{\ln2}}\,g\,\mu_y,\qquad
                          g(u)=u\ln2.                     \tag{5}
$$
The unrestricted limit in (1) is
$$
       \rho_y=y\sum_{l\ge0} b^l
                   (u\mapsto y(1-b^l u))_*\lambda_y.       \tag{6}
$$
Use only $l=0$ if $y$ is nonperiodic. For a target of least period
$P$ use $b=3^{J_P(y)}2^{-P}<1$.

### Phases

For the remaining statements assume the finite-place
rational Subspace Theorem over $\mathbb Q$ at $\infty,2,3$.
In each of the following cases take $g=1$. The exact gauge
identity is
$$
               \mathcal H^h\!\restriction_F
                         =\frac{a}{\sqrt{\ln2}}\,\mu .       \tag{7}
$$

* Project either first-visit set in (5) and $\mu_y$ by
  $-\log_2$ modulo any fixed circumference $P>0$, giving
  $F,\mu$.
* Take any union $A$ of escaping components. Escape means
  an unbounded orbit. Components are defined by paths
  meeting at possibly different dates. On $A$ use the phases
  $$
   -\log_2 D_\infty(x)\pmod{\Delta},\qquad
   D_\infty(x)=\lim_n\frac{x3^{J_n(x)}}{2^nT^nx},\qquad
                  \Delta=\log_2(4/3).
  $$
  Use the empirical limit $\mu=\tau_A$ over $x\in A$ with
  the same divisor $X$. Use the closed phase set $F_A$ from
  all of $A$ or $S_A$ using only $x\in A$ prime to six.

For the simple spectrum $\mathcal S$ close the phases of
all finite paths with distinct sites, using the finite ratio
in place of $D_\infty$ on the circle of circumference
$\Delta$. Write $F_\epsilon$ for a closed neighborhood and
$B(\mathcal S)$ for the points at which every open arc $I$
containing the point satisfies
$\sqrt{\log_2(1/\epsilon)}\,|I\cap\mathcal S_\epsilon|\to\infty$.
For $E$ all escaping starts we have
$$
 \mathcal H^h\!\restriction_{B(\mathcal S)}
       =\frac{a}{\sqrt{\ln2}}\,\tau_E,\qquad
 \mathcal H^h(B(\mathcal S))
       =\frac{a}{\sqrt{\ln2}}\,d_E,                         \tag{8}
$$
where $d_E$ is the natural density of $E$.

### Joint sampling at several radii

Keep the Subspace Theorem hypothesis. Use the line setting
$(F,\mu,g)$ of (5) with $\mu=\mu_y$, or either circle
setting of (7). Fix $0<t_1<\cdots<t_d$ and let $H\to\infty$.
For all coordinates use the **same** denominator $\sqrt H$,
$$
       r_i=2^{-H t_i},\qquad
       X_i(u)=\frac{a\,g(u)}{\sqrt H}
                   \frac{\mu([u-r_i,u+r_i])}{2r_i}.
$$
Let $W$ have three independent Brownian coordinates from
zero of variance rate $1/2$ each. Let $Z$ start at $t_1$
with density $2x e^{-x^2/t_1}/t_1$ on $x>0$ and follow
one-dimensional Brownian motion of variance rate $1/2$
absorbed at zero. For bounded continuous $G$ on
$[0,\infty)^d$, uniformly over targets $y$ or families
$A$ and intervals or arcs $I$,
$$
 \begin{split}
 \int_I G(X(u))\,d\mu(u)
     &=\mu(I)\,\mathbb E G((\|W_{t_i}\|)_i)+o(1),\\
 \sqrt H\int_{I\cap F_{r_1}}G(X(u))\,du
     &=\frac{2a}{\sqrt{\pi t_1}}\int_I g\,d\mu\,
                              \mathbb E G((Z_{t_i})_i)+o(1).
 \end{split}                                               \tag{9}
$$
The errors are additive. The length sample uses the
neighborhood at the largest radius, even for tests on
later coordinates.

## What it says

The density in (1) uses the entire closure. Exceptional
paths and repeated visits are included. At an integer
target (6) separates exactly the first visit and its
possible returns. The two joint laws in (9) describe the
effect of choosing a center according to accumulated mass
or according to length. In the length law a smaller window
can have limiting mass zero. Weighting by the last
coordinate gives the radial law in the mass sample.

## What it does not give

No escape or cycle is excluded. The unrestricted second
moment at every positive integer does not follow from (3),
and the Fourier integral in (4) gives no pointwise decay.
The joint laws concern finitely many prescribed scales.
They give no convergence on a space of paths and no uniform
relative error after dividing by a small total mass.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_index|L14197]]
bounds the strict gauge above and below at units.
[[theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_index|L14313]]
compares the first-visit gauge to the limiting law.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
compares null sets on unions of components.
[[theory/models_computation/tao_power_rate/L14551_sampling_strict_inverse_sections/_index|L14551]]
averages integer sections with a strict site test. The
strict test in (1) uses only the multiplier. Here the
exact Hausdorff density is obtained first on finite lists
and then on all the stated closures.

[[theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts/_index|L14407]]
gives a Maxwell limit for a sampled tilted minimum.
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]]
gives the exact neighborhood and sampling formulas for one
radius. The transition estimate here is uniform in events
on a coarser grid. It gives the joint laws and the almost
sure upper density needed for an exact gauge.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for exact
Hausdorff measure and gauge, ternary sections and fibers,
disintegration, first-visit marks, iterated logarithms,
local mass, absorbed Brownian motion and Fourier energy.
The comparison is with that corpus. No outside priority
claim is made.

## Standing

Tier 0. An Astra author supplied the statements and arguments
in working notes. An Astra reader independent of that writer
and of the card author read the source arguments, including
the restart estimates, the finite unions, the upper density,
the record sums and the projection steps. The Astra card
author read and rederived the proofs. This derivation starts
from the formal strict sections, removes one returning prefix
for first visits at periodic targets and uses the existing
null-set theorem to handle the escaping closure. The input
statements below were read as inputs without deriving their
proofs. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
gives uniform integrability of the ternary densities in (2).
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds survival after a small gap.
[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_index|L14197]]
supplies the finite upper gauge and removes paths without
complete cuts. The strict integer lower bound and reciprocal
first-visit row in (5) use `strict_bands_measure`,
`strict_bands_convolution` and `first_arrivals_uniform_mass`
in `paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
For the grid estimates, `eng_residue_lemma` in
`paper/parts/p07_machinery/ternary_digits.tex` erases one
starting class. `eng_pair_chain` and `two_paths_common_bits_clock`
in `paper/parts/p07_machinery/two_paths_common_bits.tex`
control the gap and its clock. `tracks_restart` in
`paper/parts/p02_two_starts/pair_law.tex` and
`short_intervals_family` in
`paper/parts/p02_two_starts/short_intervals.tex` give the
delayed restart and the bound on the number of states.

[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
separates projected sheets and disjoint branches.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
controls gauge-null sets on the escaping mark line.
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
gives the approximation for moving targets.
[[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]]
gives the finite visitor approximations on escape, their
support and the divergence set.
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]]
gives the total neighborhood length for (9).

The [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
supplies the separation hypothesis through L14174 in
(7)–(9). The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|form in Corvaja and Zannier, p. 741]]
also enters the total length input through L15452. Both
use fixed systems of independent rational forms at infinity,
2 and 3 in fixed dimensions at least two with a fixed positive
saving. The library checked the statements against the print.
Their proofs are taken as inputs.

## How to verify

Check the lift, the strict row error, both directions of the
upper-density argument, and the extra closure points in the
[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_proof|proof]].
In the [[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/transitions|transition calculation]]
check the time left at the last restart and that the
small cells are recombined before exposing the remaining
low bits. The [[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/scales|sampling calculation]]
explains the last-coordinate weight and the roles of
separation and total length. The
[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/evidence/_index|finite comparison]]
checks record cuts, the stopping identity and the
first-visit restriction against forward enumeration.

## Roadmap

For a fixed integer target, a stronger summability estimate
for the contributions of long records could extend the
range of (3). The present estimate uses only the number of
sites in each octave and a bound on the multiplier of each.
