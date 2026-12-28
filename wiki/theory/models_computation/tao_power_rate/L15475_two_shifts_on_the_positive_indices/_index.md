---
name: theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices
desc: |
  Each component supports the same pair of backward shifts
  exactly when a ternary offset law is comparable with Haar
  on the units. This holds at the Bergman and Hardy weights
  under the rational Subspace Theorem. Reducing subspaces
  still distinguish components.
tags: []
sources: []
id: L15475
statement: |
  Let T(2x)=x, T(2x+1)=3x+2. Use x>=1 or x>=3 and omit
  edges leaving this domain. Choose a nonempty union E of
  weak components. On complex coefficients with squared norm
  sum_{x in E} |a_x|^2/(x+1)^alpha for real alpha, send z^x
  by P to z^(Tx) if retained, zero otherwise. Put r^2=2^alpha,
  t=3^(-alpha), p=t/(3+t), q=1-p, R^2=r^2/q, D^2=max(R^2,r^2 t)
  with positive radii. P is bounded with spectral radius D.
  Its reducing subspaces are exactly the closed spans of unions
  of components in E. For E the whole domain irreducibility is
  equivalent to Collatz. Write S for the forward unilateral shift
  of countably infinite multiplicity. The following are equivalent.
  (i) P is boundedly similar to one or a direct sum of two scalar
  multiples of unilateral backward shifts of arbitrary multiplicity.
  (ii) P is boundedly similar to R S* direct sum r S*.
  (iii) With J_n counting odd departures before step n,
  U_n(y)=q^n sum_{T^n x=y} t^J_n(x) is bounded above and away
  from zero uniformly over n>=0 and all positive y prime to three.
  (iv) For the positions s_j from 1 of ones in independent bits
  of bias p, the law of sum_j 3^(j-1) 2^(-s_j) on Z_3 has Haar
  density bounded above and away from zero a.e. on the units.
  These conditions fail at p>=1/3. When they hold, the spectrum
  and Fredholm essential spectrum are the closed disk of radius R,
  the eigenvalues are its interior with infinite multiplicity,
  P* has no eigenvalues and has approximate point spectrum the
  circles of radii R and r, and (P/R)^n tends strongly to zero.
  Assume the rational Subspace Theorem at infinity, 2 and 3
  for the following specialization. If 0<p<p2 where
  -p2 ln p2-(1-p2) ln(1-p2)=2p2 ln 3 and 0<p2<1, (i)-(iv)
  hold, U_n tends uniformly to a continuous offset density F,
  and ||(P/R)^n||^2 converges, to max F when alpha>=0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14177, L15474, L15476]
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_proof|_proof]]: Compare true columns with weighted inverse levels. The slow
shift selects multiples of three. A geometric bound on the
even-edge error recovers the true columns from unit row bounds.

[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/components|components]]: A weighted diagonal separates all large labels at every
nonzero exponent. At exponent zero the unordered inverse
branches distinguish successive trits. In either case reducing
subspaces select unions of components.

[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/evidence/_index|evidence/]]: Compare corrected and plain inverse rows against the
forward map, with and without the low indices. Test
whether finite unordered trees separate unit targets.

[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/shifts|shifts]]: A diagonal change makes the unit block of the adjoint an
isometry. A convergent operator series separates it from
doubling on multiples of three. Both shifts have countably
infinite multiplicity on every component.

***

**The same two shifts describe every component at the Bergman
and Hardy weights, although the reducing subspaces still record
the components.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$. Choose either domain $x\ge1$
or $x\ge3$, deleting edges that leave it. Take any nonempty
union $E$ of connected components after forgetting directions.
On the complex Hilbert space with squared norm
$$
    \left\|\sum_{x\in E}a_x z^x\right\|_\alpha^2
      =\sum_{x\in E}\frac{|a_x|^2}{(x+1)^\alpha}
$$
send $z^x$ by $P$ to $z^{Tx}$ if retained and to zero otherwise.
For $\alpha\in\mathbb R$ put
$$
  r^2=2^\alpha,\qquad t=3^{-\alpha},\qquad p=\frac{t}{3+t},
  \qquad q=1-p,\qquad R^2=r^2/q,\qquad D^2=\max(R^2,r^2t).
$$
Take positive radii. Then $P$ is bounded with spectral radius
$D$. Its reducing subspaces are exactly the closed spans of
unions of components in $E$. On either whole domain irreducibility
is equivalent to every positive integer reaching one.

Let $S_\infty$ be the forward unilateral shift of countably
infinite multiplicity. Similarity means conjugation by a
bounded invertible map with bounded inverse. The following
conditions are equivalent.

1. $P$ is similar to a scalar multiple of a unilateral backward
   shift or to a direct sum of two such operators, with arbitrary
   multiplicities.
2. $P\sim R S_\infty^*\oplus r S_\infty^*$.
3. Writing $J_n(x)$ for the count of odd departures before step
   $n$, the rows $U_n(y)=q^n\sum_{T^n x=y}t^{J_n(x)}$ have common
   positive lower and finite upper bounds over all $n\ge0$ and
   all positive integers $y$ prime to three. The sum uses every
   positive integer source.
4. For independent bits of bias $p$, let $s_j$ be their one
   positions starting at one. The law of
   $\sum_{j\ge1}3^{j-1}2^{-s_j}$ on $\mathbb Z_3$ has a density
   relative to Haar probability bounded above and bounded away
   from zero almost everywhere on the units.

All four fail for $p\ge1/3$, equivalently $\alpha\le\log_3(2/3)$.
When they hold, the spectrum and the Fredholm essential spectrum
of $P$ are the closed disk of radius $R$. Each point of the
open disk is an eigenvalue of infinite multiplicity, and there
are no other eigenvalues. The adjoint has no eigenvalues and
its approximate point spectrum consists of the two circles
of radii $R,r$. The powers $(P/R)^n$ tend strongly to zero.

**Sufficient range.** Assume the rational Subspace Theorem at
infinity, two, and three. Let $p_2$ solve
$$
             -p_2\ln p_2-(1-p_2)\ln(1-p_2)=2p_2\ln3
$$
in $(0,1)$. For $0<p<p_2$ the four conditions hold and the
rows $U_n$ converge uniformly to a continuous density $F$ of
the offset on $\mathbb Z_3$. Here the rows are extended by
their values on residue classes modulo $3^n$. Moreover,
$\|(P/R)^n\|^2$ has a limit, equal to $\max F$ for $\alpha\ge0$.

Indeed dividing the left side by $p_2$ gives a function of
$p_2$ with derivative $\ln(1-p_2)/p_2^2<0$. Comparing at
$1/4$ and $1/3$ uses $256>243$ and $27<36$, respectively,
so $1/4<p_2<1/3$. The sufficient range includes both rows of
the table. For $x\ge3$ the spaces are quotients by the span of
$1,z,z^2$.

| Weight | $\alpha$ | $p$ | $R$ | $r$ |
|---|---|---|---|---|
| Bergman | $1$ | $1/10$ | $\sqrt{20/9}$ | $\sqrt2$ |
| Hardy | $0$ | $1/4$ | $\sqrt{4/3}$ | $1$ |

## What it says

Multiples of three give the smaller shift. A positive fixed
function of the corrected inverse operator gives the larger
one. The arithmetic criterion for splitting is the same on a
single component and the full space. At $0<p<1/5$, equivalently
$\alpha>\log_3(4/3)$, a shorter two-factor density argument
already suffices.

## What it does not give

Similarity need not preserve orthogonal projections. In the
sufficient range the known basin and any hypothetical escaping
or extra cycle component would have the same similarity class.
This gives no exclusion of either kind of component. These
estimates leave $p_2\le p<1/3$ undecided.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
gives the Bergman quotient radius. The
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|Hardy obstruction in L1130]]
gives infinitely many independent fixed vectors and a failure
of closed range for $I-P$.
[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_index|L1131]]
keeps this obstruction after taking certain invariant quotients.
[[theory/models_computation/tao_power_rate/L14410_separating_four_forward_maps/_index|L14410]]
classifies reducing subspaces of the full unweighted forward
maps by simultaneous interpolation. Here the shift similarity
is characterized for real exponents, with the same criterion
before and after deleting the two low positive indices.
The reducing subspace argument also covers the deleted domain.

**The search behind "new".** On 2026-12-26 the claim ledger,
theory, research, and library were searched for Bergman, Béhani,
Hardy, unilateral shift, backward shift, reducing subspaces,
Fredholm essential spectrum, point spectrum, $\sqrt{20/9}$,
and the weighted inverse level formulas. No matching similarity
criterion was found. No outside literature search was made.

## Standing

Proved, tier 0. Astra working notes gave the two shifts, the
comparison of even weights, and the Bergman argument for
reducing subspaces. An Astra reader checked the notes and
gave the converse using the slow subspace and the offset
density. The Astra author of this card read the original
arguments in full and derived the proofs here, extending the
radius and commutant calculations to all real exponents and
allowing arbitrary scales in the converse. A further Astra
reader checked those derivations. The readers are distinct
from the card's author. Independence from the original writers
is unspecified. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
supplies the maximum growth rate at every $t>0$ in the radius
calculation. For the sufficient ranges,
[[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/_index|L15474]]
at one phase supplies uniform convergence and positive unit
density for $p<1/5$, and
[[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_index|L15476(a)]]
supplies them for $p<p_2$, including the Hardy case.
Both sufficient ranges inherit the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at infinity, two, and three, with fixed dimension at each use.
The library has checked the statement and imports the theorem.
The input claims are taken at their recorded standing.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_proof|column comparison]],
the [[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/shifts|similarity construction]],
and the [[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/components|commutant proof]].
Check that arbitrarily large unit representatives exist in every
component before taking the limit at fixed depth. The
[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/evidence/_index|finite checks]]
test the column weights, their correction, and unordered child
classes.

## Roadmap

The remaining range for this criterion calls for two-sided
bounds on $U_n$ at $p_2\le p<1/3$ or a sequence violating one
of them. An exponential growth rate of one for the normalized
maximum does not settle boundedness.
