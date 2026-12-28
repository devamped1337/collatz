---
name: theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks
desc: |
  The scaled length near all first-visit marks has an exact
  limit. Centered windows sampled by length give a Rayleigh law.
  Sampling by the limiting measure gives a Maxwell law. Both
  hold for escaping components. Uniformity fails after conditioning.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)."
id: L15452
statement: |
  Assume the finite-place rational Subspace Theorem over Q at
  infinity, 2 and 3. Set T(2u)=u, T(2u+1)=3u+2 on positive
  integers, theta=log_2 3, a=(1-theta/2)^(3/2), and eta=1 minus
  binary entropy at 15/(16 theta). Let J_t count odd departures.
  For each positive target y use the mark x 3^J_t/(2^t y) at
  the first visit T^t x=y. Take mu the weak limit of the sum
  of unit atoms at these marks from visitors through X divided
  by X, F either its support or the closure of all such marks,
  g(u)=u ln 2. Also allow the images of both measure and set
  under -log_2 modulo any fixed circumference P>0, with g=1.
  Alternatively take any union A of unbounded components
  (paths meeting at possibly unequal dates), and on the circle
  of circumference log_2(4/3) use minus the binary log of the
  limit of x 3^J_t/(2^t T^t x) on A. Take mu the same empirical
  limit for these phases through X, F their closure using all
  x in A or just x prime to six, g=1. For e decreasing to zero
  put H=log_2(1/e), Z(u)=a g(u) mu([u-e,u+e])/(2e sqrt H).
  For bounded continuous G on [0,infinity), uniformly over y or
  A and intervals or arcs I, with F_e the closed e-neighborhood,
  sqrt H integral over I intersect F_e of G(Z) du equals
  2a/sqrt(pi) times integral_I g dmu times E G(R) plus o(1),
  and integral_I G(Z) dmu equals mu(I) E G(M) plus o(1).
  R,M have densities 2r exp(-r^2), 4r^2 exp(-r^2)/sqrt(pi)
  on r>0. The measure formula also holds for G=ln and powers
  -1<=q<eta/(1-eta). Both hold for interval partitions with
  lengths in [c e,C e], 0<c<C fixed, using cell average mass
  per length in place of the window average and positive-mass
  cells in place of F_e. Uniformity over y need not hold for
  the measure formula divided by total mass or for the length
  error relative to total mass. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14125, L14130, L14135, L14150, L14158, L14174, L14552, L14553, L15106, L15107]
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_proof|_proof]]: Add mutually singular stopped laws. Match the reciprocal
mass bound to a cover of the closure. Approximate all targets
and escaping families by finite lists. Transfer the mass
and length distributions to arbitrary meshes and windows.

[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/cover|cover]]: Find an octave representative up to a short perturbation.
Control the entire perturbed family by synchronized classes,
then count distinct mark outputs by the two endpoint records.

[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/evidence/_index|evidence/]]: Check both orders of the minimum and the first visit.
Translate both coordinates of the output at the octave seam.

[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/moments|moments]]: Unfold products on the logarithmic circle. Ordered count
differences give the constants. A projected recurrence
carries the estimates to limiting measures.

[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows|rows]]: Compare two logarithmic starting points up to their
respective stops. Retain the counts before a fair restart
and the limiting mark on agreement.

***

**The exact neighborhood length follows from the mass seen at
a typical visit, even though the closed set includes marks
outside the support of the limiting law.**

## Statement

Assume the finite-place rational Subspace Theorem over $\mathbb Q$
at $\infty,2,3$. Use $T(2u)=u,\ T(2u+1)=3u+2$ on positive
integers. Write $J_t=J_t(x)$ for the number of odd departures
in the first $t$ steps from $x$. Set
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 a_0=\gamma^{3/2},\qquad
 \eta=1-H_2(15/(16\theta)),
$$
where $H_2(v)=-v\log_2 v-(1-v)\log_2(1-v)$.
Use the following choices of measure $\mu$, closed set $F$, and
function $g$. Empirical limits below give each included start
$x\le X$ mass $1/X$ before taking $X\to\infty$.

* At the first visit $T^t x=y$ to any positive target put
  $D_y(x)=x3^{J_t}/(2^ty)$. Take the limiting mark measure
  $\mu_y$ of the visitors, $F$ either its support $K'_y$ or the
  closure $K_y$ of all the marks, and $g(u)=u\ln2$.
* Take the images of $\mu_y$ and either set by $-\log_2$ modulo
  any fixed circumference $P>0$, with $g=1$.
* Take any union $A$ of escaping components. Escaping means
  unbounded. Two paths belong to one component when they meet
  at possibly unequal dates. On $A$ use
  $D_\infty(x)=\lim_t x3^{J_t}/(2^tT^tx)$ and the phase
  $-\log_2 D_\infty(x)$ modulo $\Delta=\log_2(4/3)$. Take the
  limiting phase measure $\tau_A$, $F$ its phase closure $F_A$
  from all starts in $A$ or $S_A$ using only starts there
  prime to six, and $g=1$.

The measures and sets are those of
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
and [[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]].
Use ordinary length $du$, also on circles. For
$\epsilon\downarrow0$ put
$$
 H=\log_2(1/\epsilon),\qquad
 Z(u)=\frac{a_0g(u)}{\sqrt H}
                 \frac{\mu([u-\epsilon,u+\epsilon])}{2\epsilon}.
$$
Write $F_\epsilon$ for a closed neighborhood. For each bounded
continuous $G$ on $[0,\infty)$, uniformly in $y$ or $A$ and
intervals or arcs $I$,
$$
 \begin{aligned}
 \sqrt H\int_{I\cap F_\epsilon}G(Z(u))\,du
  &=\frac{2a_0}{\sqrt\pi}\int_I g\,d\mu\ \mathbb E G(R)+o(1),\\
 \int_I G(Z(u))\,d\mu(u)&=\mu(I)\mathbb E G(M)+o(1).
 \end{aligned}
$$
The Rayleigh variable $R$ and Maxwell variable $M$ have respective
densities $2r e^{-r^2}$ and $4r^2 e^{-r^2}/\sqrt\pi$ on $r>0$.
The second formula also holds for $G(r)=\ln r$ and for
$G(r)=r^q$ with $-1\le q<\eta/(1-\eta)$, including $q=1/50$.

Both formulas hold uniformly for partitions into intervals
or arcs of lengths in $[c\epsilon,C\epsilon]$, $0<c<C$ fixed.
Use the mass of the cell at $u$ divided by its length in
place of the centered average. Replace $F_\epsilon$ by the
union of cells of positive mass. All errors are additive.
Uniformity over targets fails in general if the second formula
is divided by $\|\mu_y\|>0$ or the first error is required
to be $o(\|\mu_y\|)$.

## What it says

Taking $G=1$ identifies the exact coefficient for both closed
sets. With the natural logarithm in the length normalization
of L15106 and L15107 multiply it by $\sqrt{\ln2}$. For example,
the divergence set $B(\mathcal S)=\{0\}\cup S_E$ in L15107,
where $E$ is all escaping starts, has normalized length tending
to $2a_0\sqrt{\ln2/\pi}$ times the natural density of escape.

For a prescribed endpoint $y$ off any extra cycle, returns
add zero phase modulo $\Delta$. Thus the normalized length
of the full endpoint set $E(y)$ at the end of the
[[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_proof|proof of L15107]]
tends to $2a_0\sqrt{\ln2/\pi}\|\mu_y\|$.

In a physical grid of width $2^{-b}$ write $I_b(u)$ for the
cell at $u$ and $W(u)=2^b\mu_y(I_b(u))/\sqrt b$.
The Rayleigh tail gives, uniformly over $I,y$ and $t\ge0$,
$$
 \sqrt b\,|\{u\in I:W(u)>t\}|
 =\frac{2a_0}{\sqrt\pi}\int_I g(u)
            \exp(-a_0^2g(u)^2t^2)\,d\mu_y(u)+o(1).
$$
Indeed the continuous limit distribution permits upper and
lower continuous approximations at each threshold. A finite
grid of thresholds and monotonicity give uniformity, including
the tail since $g$ stays bounded away from zero on the mark
range. Partition that range into short intervals to freeze
$g$. At zero use the occupied length.

The logarithm gives the first correction to entropy. On the
circle of circumference $P$ let $H_b$ be the base-two entropy of
the grid cell of width $P2^{-b}$ under $\mu/m$, $m=\|\mu\|>0$.
Expanding the log of its probability gives
$$
 mH_b=m\left(b-\tfrac12\log_2 b+\log_2(ma_0/P)
                         -\mathbb E\log_2 M\right)+o(1).
$$
This error is uniform since $H=b-\log_2 P$ for that mesh.

## What it does not give

The limits concern one resolution at a time. They give no
almost sure convergence as the radius decreases. A vanishing
escape measure or the absence of other cycles would require
further information. For $3\mid y$ one has $\mu_y=0$ and
$K_y=\{1\}$, so the additive normalization still applies.

## What was on file and what is new

L15106, L15107, and the length estimates in
`paper/parts/p04_backward_tree/arrival_profiles.tex` give
comparisons up to constants. The limit here is local, with
an explicit coefficient and uniform additive errors.
[[theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts/_index|L14407]]
has a Maxwell limit for one fixed head at tilt $1/128$ in one
logarithmic coordinate. Here a tilt of $1/16$ is used in the
proof. The result covers unrestricted first visits, including
arbitrarily late visits after the minimum, and compares the
two ways of sampling the same neighborhood.
[[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_index|L13820]]
and [[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059]]
give related distributions for multiplicities of finite words.
The random variables here are masses of a limiting measure.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for first-visit and
terminal marks, neighborhood lengths, Minkowski content,
Rayleigh and Maxwell laws, local clock mass, and sampled
density. The paper's first-visit and error results were
compared as well. This is a corpus comparison. No literature
priority is claimed.

## Standing

Proved on the stated hypothesis at tier 0, recorded by Plasma AI.
The statements and arguments come from Astra working notes
on terminal corrections and an Astra reader's extensions for
centered intervals, moment bounds, and conditioning. A separate
Astra reader checked the comparison of stops, the projected
recurrence, the cover, and the uniform sampling and moment
arguments, including the extensions. The same reader examined
a second derivation of the length and sampling laws. This
reader was independent of
the authors of those arguments and of the card author.
The Astra card author derived the stopping and projection
formulas, the comparisons of two clocks and many perturbed
starts, the sharp cover, and the transfers to all the stated
measures and tests. The earlier results below and the named
paper estimates in the proof were read as inputs without
deriving their proofs. No verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the minimum convention and landing bounds.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
controls reciprocal sums on simple paths.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
and the first-visit estimates used there supply strict arrival
and limiting mark laws.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes the odd congruence in a projected row.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
does this for a pair.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
handles roundings and small count differences.
[[theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags/_index|L14553]]
gives the law of the fair count gap.
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
bounds surviving triples and supplies the iteration for
moments of a population.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
separates distinct lifts and disjoint branches.
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
and [[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]]
give the residual covers and support facts.

The pair restart in `paper/parts/p02_two_starts/pair_law.tex`
uses T1(b) and T2 through `tracks_restart`.

The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Subspace Theorem in Corvaja and Zannier, p. 741]]
enters the joint progression comparison. The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|form in Evertse and Ferretti (1.1)]]
enters the separation step. Both are used for fixed
independent systems of rational forms at $\infty,2,3$, in each
fixed dimension at least two with any fixed positive saving.
The library checked the statements against the print and
takes the theorem without proof.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_proof|proof]] and run the
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/evidence/_index|finite checks]]. In particular, separate
the earlier stop from a later visit, retain the counts at the
pair restart, and check monotonicity only on the appropriate
pieces of the cover. Truncate the reciprocal before using the
length estimate.

## Roadmap

The coefficient reduces the size of $B(\mathcal S)$ in L15107
at this normalization to the escape density. It remains open
whether that density is zero, as in the
[[research/kills_and_linear_floor/open_leads|component density test]].
The extra cycle question uses the unrestricted spectrum.
