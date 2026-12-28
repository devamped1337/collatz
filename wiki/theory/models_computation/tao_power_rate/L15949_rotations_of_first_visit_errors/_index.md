---
name: theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors
desc: |
  Disjoint visitor sets have negligible overlap of their
  error neighborhoods, uniformly in both targets and
  the rotation. A weighted average of integer translates
  of one smoothed law has a sequential normal limit.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)."
  - "Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition (7), p. 160."
id: L15949
statement: |
  Assume the rational Subspace Theorem at infinity, two and
  three. Take positive T(2x)=x, T(2x+1)=3x+2, binary logs,
  gamma=1-(log 3)/2, Delta=2 gamma. Let P(y) be all visitors
  including date zero. At first visit to y in t steps with
  j odd departures put D_y(x)=x 3^j/(2^t y). On the circle
  of length Delta use the closure F_y of all -log D_y
  and their weak limiting measure rho_y with mass 1/X per
  visitor x<=X before taking the limit. Write d_y for its
  mass, U_y for the closed h-neighborhood of F_y and
  m_h for arc length times sqrt(log(1/h)).
  (a) As h decreases to zero, m_h((s+U_y) intersect U_z)
  tends to zero uniformly over disjoint P(y),P(z) and all
  rotations s, also for y=z with s bounded away from zero.
  Some odd y with z=Ty has liminf_h inf_s m_h((s+U_y)
  minus U_z)>0 iff there is a cycle other than {1,2}.
  (b) Uniformly in y, min_s rho_y(outside s+U_1) equals
  d_y [y misses one]+o(1). Its supremum tends to the
  largest density of a meeting component missing one,
  or zero if absent. At fixed y prime to three take first
  visits by 5N to y and by 6N to one from starts through
  2^N. With one common rotation and witness reuse the
  maximal fraction of first-list phases within any given
  tolerance tending to zero of the rotated second list
  tends to [y reaches one], eventually one on success.
  (c) Use rho_y or the analogous limiting error measure
  on one escaping component at infinite time, of mass p.
  Let a_n be its density relative to probability length
  after convolution with a fixed smooth probability bump
  scaled to radius 2^(-n). For compactly supported real
  Lipschitz psi of integral zero and squared integral one,
  take u uniform on the circle, L>=1, and sum over integer h
  psi(h/(L sqrt n)) a_n(u+h) divided by sqrt(L n).
  The limsup as integer n tends to infinity of its first
  Wasserstein distance to N(0,4p(1-p)/sqrt(pi gamma))
  is O(L^(-1/2)) for fixed measure and profile.
  Assuming also Rhin (1987) (7) via L328, at fixed n
  the sum tends uniformly to zero as L tends to infinity.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L328, L13897, L14130, L14131, L14135, L14158, L14174, L15107, L15318, L15444, L15452]
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/_proof|_proof]]: Pass from inverse paths to moving targets. Compare a
smoothed law to one octave of actual clocks and remove
those clocks before taking a normal limit.

[[theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/evidence/_index|evidence/]]: Check a common rotation on finite lists and compare
two counts of covered entries. Unfold finite histograms
using signed clocks.

***

**One rotation cannot cover a positive limiting fraction of
the first visits to a missed target by first visits to one.**
The tolerance can decrease arbitrarily slowly. A second test
uses only the law at one and recovers the variance of the
indicator of reaching one.

## Statement

Assume the rational Subspace Theorem at $\infty,2,3$.
Write $\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$,
$\Delta=2\gamma$ and $\mathbb T=\mathbb R/\Delta\mathbb Z$.
Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
For $x$ visiting $y$ let $t$ be its first visit time,
including zero, and $j$ the number of odd departures before
$t$. Set
$$
 D_y(x)=\frac{x3^j}{2^t y},\qquad E_y(x)=-\log D_y(x)\bmod\Delta .
$$
Let $P(y)$ be the set of these visitors, $F_y$ the closure
of all their phases $E_y(x)$ and $\rho_y$ their empirical
weak limit with weight $1/X$ per visitor through $X$.
Its mass $d_y$ is the natural visitor density. Put
$U_y=(F_y)_h$ for the closed $h$-neighborhood and
$m_h(B)=\sqrt{\log(1/h)}\,|B|$ using ordinary arc length.

**(a) Intersections.** As $h\downarrow0$,
$$
 m_h((s+U_y)\cap U_z)=o(1)                                     \tag{1}
$$
uniformly for disjoint $P(y),P(z)$ and all rotations $s$.
This also holds for $y=z$ with distance of $s$ from zero
at least any fixed $\epsilon>0$. If $y$ visits $z$, two
rotations of $U_z$ always cover $U_y$. There is a cycle
other than $\{1,2\}$ if and only if for some odd $y$,
with $z=Ty$,
$$
 \liminf_{h\downarrow0}\inf_s m_h((s+U_y)\setminus U_z)>0 .       \tag{2}
$$

**(b) Best coverage by visits to one.** Uniformly in $y$,
$$
 B_h(y)=\min_s\rho_y(\mathbb T\setminus(s+U_1))
        =d_y\mathbf1_{\{y\notin P(1)\}}+o(1).                   \tag{3}
$$
The supremum over $y$ tends to the largest natural density
of a component missing one, or zero if there is none.
Components are defined by meeting at possibly unequal dates.

Fix $y$ prime to three. Among $x\le2^N$ list first visits
to $y$ by $5N$ and separately first visits to one by $6N$.
Take any $\epsilon_N\ge0$ tending to zero. Maximize over
one common rotation of the second list the fraction of
first-list entries within $\epsilon_N$ of a rotated entry.
Allow witness reuse and count each start once on its list.
The first list is eventually nonempty. The maximum tends
to zero if $y$ misses one and is eventually one otherwise.

**(c) Averaging translations.** Take $\rho=\rho_y$ at
a fixed target or use one escaping component $A$ and
the empirical limit $\rho$ on $A$ of
$$
 -\log\lim_{t\to\infty}\frac{x3^{J_t(x)}}{2^t T^t x}
 \pmod\Delta ,
$$
where $J_t$ counts odd departures through step $t$,
excluding the site at date $t$. Put $p=\rho(\mathbb T)$.
Convolve with the law modulo $\Delta$ of $2^{-n}W$ for
a fixed smooth probability density of $W$ supported
on $[-1,1]$. Write $a_n$ for the resulting density
relative to probability length. Take real compactly
supported Lipschitz $\psi$ on the line with $\int\psi=0$
and $\int\psi^2=1$. For uniform $u$ on the circle set
$$
 Z_{n,L}=\frac1{\sqrt{Ln}}\sum_{j\in\mathbb Z}
    \psi\left(\frac j{L\sqrt n}\right)a_n(u+j),\qquad
 c_0=\frac4{\sqrt{\pi\gamma}} .
$$
With $W_1$ the supremum of expectation differences over
one-Lipschitz real tests, for $L\ge1$,
$$
 \limsup_{n\to\infty}
 W_1\big(\mathcal L(Z_{n,L}),\mathcal N(0,c_0p(1-p))\big)
 \ll_{\rho,\psi,W} L^{-1/2}.                                   \tag{4}
$$
At each fixed positive integer $n$, assuming also Rhin's
Proposition (7), $Z_{n,L}\to0$ uniformly as $L\to\infty$.

## What it says

For the measure at one, use $f=\mathbf1_{P(1)}$ with
$f(0)=0$, $U$ uniform on $[1,2]$ and
$B_N=N^{-1}\sum_{i=1}^N f(\lfloor(4/3)^iU\rfloor)$.
With $c_*=4-\sqrt2/2-(9\arctan\sqrt2+\sqrt2)/\pi$,
$$
 \lim_N\mathbb E(B_{2N}-B_N)^2
 =\frac{\pi c_*}{2c_0}
    \lim_{L\to\infty}\limsup_{n\to\infty}
            (\mathbb E|Z_{n,L}|)^2.                            \tag{5}
$$
This follows from (4), the absolute first moment of a
centered normal and the doubling calculation of L15318.
Alternatively use the conditional law $\rho_1/p$. Then
the sequential cosine expectation tends to
$b=\exp(-c_0(1-p)/(2p))$, giving $p=(1-2\ln(b)/c_0)^{-1}$.

## What it does not give

There is no rate in the inner depth limit and no assertion
of convergence of the raw second moments in (4). The
uniform errors in (1) and (3) are additive. They need
not remain small after division by a moving target mass.
A single match proves nothing since the rotation is free.
No lower bound on the covered fraction for an unknown
target follows. Both L526 and L529 remain open.

## Comparison and standing

L15452 computes individual tube lengths and local masses.
Here the disjointness test optimizes over translations of
the closed sets, including phases outside the supports.
The list comparison imposes no condition on intermediate
heights. The normal approximation retains the actual
first-visit error after arbitrary late arrival.

Recorded by Plasma AI at tier 0. The working notes
*Uniform separation by first-visit errors* and *A normal
limit for the original measures of errors* supplied (1),
(3) and the sequential limit. Their accompanying analyses
supplied (2) and the quantitative normal comparison.
The original writer and reader models are unconfirmed.
A GPT-6 Astra reader independent of this card author
reconstructed the uniform comparison and sequential
limit. The GPT-6 card author derived the arguments here,
using a finite affine list for the spatial comparison
and deriving the quantitative bound and cycle test.
The source reading does not certify the rewrite.
No formal proof or independent verification tier is claimed.

**Dependency roles.** The following inputs are tier 0.
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]]
gives both scaled length and a positive moment on partitions.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives atomless visitor laws of positive mass for units modulo three.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
gives inverse paths and separation, including its proof for
disjoint visitors.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and [[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]]
supply component densities and exhaustion along a ray.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
controls the arrival date and the truncated clock.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes the odd residue condition at a restart.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds disagreement under rounding.
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_index|L15444]]
supplies the affine comparison in its proof.
[[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_index|L15318]]
gives the left side of (5) as $c_*p(1-p)$.

The arguments inherit the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
through L14174 and L15452, and the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|form in Corvaja and Zannier, p. 741]]
through L15452 and L15444. Use independent rational forms
at each of $\infty,2,3$ in fixed dimension at each accuracy,
with fixed positive saving. Only the reverse limit uses
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 at tier 1]]
through its derivation from
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition (7), p. 160]]
with zero constant term and two integer coefficients of
height at least two. The library checked the statements
against print and takes the proofs as inputs.

## How to verify

Read the [proof](_proof.md), particularly the compact
subset argument in §3 and the order of the limits in §6.
Run the [[theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/evidence/_index|finite checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/evidence/main.py
~~~

## Roadmap

It suffices to show positive upper limiting coverage in
(b) for each possible least missed positive integer prime
to three. Such a least miss would be odd and bigger than
one. If it were $1$ modulo four, two steps would reach
a smaller unit. If it were $2$ modulo three, its smaller
odd predecessor $(2y-1)/3$ would be divisible by three,
so $y$ would be $5$ modulo nine. This leaves only
$7,19,23,31$ modulo 36. Every trajectory contains a unit
after an odd step. No such lower estimate is known here.
