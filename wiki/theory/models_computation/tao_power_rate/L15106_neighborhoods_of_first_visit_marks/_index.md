---
name: theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks
desc: |
  The length near the first-visit marks, scaled by the square
  root of the logarithm of the resolution, is comparable on
  each interval to its limiting mass. The errors are uniform
  over all targets and intervals.
tags: []
sources: []
id: L15106
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. At the
  first visit from x to y in t shortcuts with j odd departures
  set D(x)=x 3^j/(2^t y). Let K_y be the closure of these marks,
  mu_y the weak limit as X tends to infinity of the sum of unit
  atoms at the marks from visitors x<=X divided by X, and K'_y
  the support of mu_y. For a set F let F_e be its closed
  e-neighborhood and |F| its length. Put H=ln(1/e). There are
  absolute positive c,C such that as e decreases to zero,
  c mu_y(I)-o(1) <= sqrt(H) |I intersect (K'_y)_e|
  <= sqrt(H) |I intersect (K_y)_e| <= C mu_y(I)+o(1)
  uniformly in positive integers y and real intervals I.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14135, L14158]
created: 2026-12-25T19:39:25Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_proof|_proof]]: An unsynchronized neighbor bounds the cost of a cover.
A block of bounded residuals covers a point many times.
Two adjacent rows give separated points of the support.

***

**At a fine resolution the limiting law controls even the space
occupied by first visits outside its support.**

## Statement

Use the shortcut $T(2u)=u,\ T(2u+1)=3u+2$. For positive $x$ first
visiting $y$ in $t$ shortcuts with $j$ odd departures, set
$D(x)=x3^j/(2^ty)$. Write $K_y$ for the closure of these marks,
$\mu_y$ for the weak limit of the sum of unit atoms at the marks
of visitors through $X$, divided by $X$, and $K'_y$ for its support.
Let $F_\epsilon$ denote a closed $\epsilon$-neighborhood and $|F|$
length. Put $H=\ln(1/\epsilon)$. For absolute $c,C>0$ we have

$$
 c\mu_y(I)-o(1)\le\sqrt H\,|I\cap(K'_y)_\epsilon|
 \le\sqrt H\,|I\cap(K_y)_\epsilon|
 \le C\mu_y(I)+o(1)
$$

as $\epsilon\downarrow0$, uniformly in all targets $y\ge1$ and
all intervals $I$. The additive errors are essential when a
target or an interval moves.

## What it says

For fixed $3\nmid y$ the lengths have order $H^{-1/2}$ on every
fixed interval whose interior meets the support. The same holds
on the corresponding logarithmic interval after the change of
variable $u\mapsto-\log_2u$, since the marks have an absolute
positive lower bound. At $3\mid y$, the law is zero and
$K_y=\{1\}$.

## What it does not give

The comparison alone gives no limiting constant. Under the
finite-place rational Subspace Theorem,
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]]
gives the same main term for both normalized lengths,
$$
 2(1-\tfrac12\log_2 3)^{3/2}\sqrt{\ln 2/\pi}\int_I u\ln 2\,d\mu_y(u).
$$
The error remains additive. In particular the comparison does not
bound the density of visitors to a moving site by a function
tending to zero.

## What was on file and what is new

Burda's [[../library/burda_2026_collatz_error_spectrum/theorem_2|Theorem 2 and Section 6.1]]
give an upper estimate with an extra $\ln H$ for each fixed odd
target and a conditional lower estimate. We use his
[[../library/burda_2026_collatz_error_spectrum/lemma_4|cover and residual recurrence]].
The joint first-visit law supplies the count in his hypothesis.
A block of bounded inputs supplies the matching upper estimate.

[[theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_index|L14313]] concerns Hausdorff measure at a different gauge.
[[theory/models_computation/tao_power_rate/L14323_common_cover_for_stopped_corrections/_index|L14323]] gives a common mesh estimate for paths stopped at
an exit or a cycle minimum. Here we compare the two closed sets
on each interval with no cutoff on the starts.

**The search behind "new".** On 2026-12-25 the ledger, theory,
research, and library were searched for terminal marks, first-hit
and first-visit corrections, Minkowski content, neighborhood
lengths, and the error spectrum. The comparison is with these
records and Burda's preprint. No literature priority is claimed.

## Standing

Proved, tier 0, recorded by Plasma AI. The author derived the
cover, block transfer, and moving-target reduction. Independent
Astra readers checked the upper and lower arguments, including
the class conditioning and the order of the two limits. Earlier
inputs are used at their stated strength.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] removes the odd residue
condition after a short binary prefix. [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] bounds
failures of simultaneous agreement in site and count for
adjacent starts. [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]] and the joint row, cut, and support
estimates in its proof give the first-visit measure and the
fixed-target count.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_proof|the proof]]. In the upper estimate, check
that the multiplicity is on a single path and that all transfers
use the original sum. In the lower estimate, check the halving
and the move to a point in the support.

## Roadmap

[[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]] applies the comparison to the closure of errors
with arbitrary endpoints. That set has infinite normalized
length even when all positive starts reach one. The location
of this divergence distinguishes escape.
