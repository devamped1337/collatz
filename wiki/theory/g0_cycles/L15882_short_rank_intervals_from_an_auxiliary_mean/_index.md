---
name: theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean
desc: |
  For 1/250 <= kappa <= 3/100, the fourth moment
  on short rank intervals saves K^(3 kappa) through
  exponent 57/35 - 4 kappa/9 under Bourgain's uniform
  estimate and the mean theorem of Robert and Sargos.
tags: []
sources: []
id: L15882
statement: |
  Assume the uniform version of Bourgain's Theorem 4
  (3.19) in L15881 and Robert and Sargos, Theorem 1 (1.9).
  For fixed 1/250<=kappa<=3/100, C>0 and epsilon>0, put
  d=57/35-4 kappa/9. For every integer K>=2 and integer
  interval I in [0,K) of size at most C K^(1-kappa),
  write S_I(t)=K^(-1) sum_(j in I) exp(2 pi i t 2^(j/K)).
  The integral of |S_I(t)|^4 over |t|<=K^d is
  O_(C,kappa,epsilon)(K^(-3 kappa+epsilon)). [map: none]
status: proved
tier: 0
depends_on: [L15881]
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_proof|_proof]]: Use the third derivative mean on each band of
auxiliary frequencies. Check the outer spacing
and level bounds on a polytope cut by the
switch between two choices of length.

[[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/evidence/_index|evidence/]]: Check both endpoints of the auxiliary band and
the outer level inequalities on the polytope for
1/250 <= kappa <= 3/100.

***

**A mean estimate for the auxiliary frequencies
extends the fourth moment bound to intervals of
length $O(K^{97/100})$.**

## Statement

Assume the uniform version of Bourgain's Theorem 4
in L15881 and [[../library/robert_sargos_2003_third_derivative_test/theorem_1|Robert and Sargos, Theorem 1, (1.9)]].
For fixed $1/250\le\kappa\le3/100$ put
$d=57/35-4\kappa/9$. Let $K\ge2$ be integral and
$I$ an interval of integers in $[0,K)$ with
$|I|\le C K^{1-\kappa}$, $C>0$ fixed. Then for
every $\varepsilon>0$,
$$
 \int_{-K^d}^{K^d}
   \left|\frac1K\sum_{j\in I}\exp(2\pi i t2^{j/K})\right|^4dt
               \ll_{C,\kappa,\varepsilon} K^{-3\kappa+\varepsilon}.
$$

## What it says

At $\kappa=3/100$ the normalization remains $1/K$ and
the bound is $O_{C,\varepsilon}(K^{-9/100+\varepsilon})$.
The [[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_index|bound for two restricted sides of a shape]]
uses the saving on four intervals at once.

## What it does not give

At the common endpoint $\kappa=1/250$ the radius of
L15881 is larger. The present estimate does not extend
the slope $11/35$ to the rest of the range. It gives
no fourth moment for labels with arbitrary errors.

## What was on file and what is new

L15668 gives a bound on the full progression at
$1301/801$. L15881 gives a localized estimate through
$\kappa=1/250$. Here a four-term third derivative
mean replaces the inner spacing argument. The
[proof](_proof.md) accounts for the loss from the
wider integer tolerance in the outer count.

**The search behind "new".** On 2026-12-27 a targeted
comparison of the ledger, cycle theory and research,
the frontiers, the library index, and related claim
drafts used the three fractions $3503/2159$,
$1301/801$, and $57/35$, and fourth moments on
geometric progressions. No literature priority search
was made.

## Standing

Proved, tier 0, under the stated analytic inputs.
A GPT-6 working argument supplied the localized bound.
A separate GPT-6 reader independent of the writer and
card author checked the source argument and its
comparisons conditional on the auxiliary mean. A
separate GPT-6 source reader checked the application
of the published estimate. These were source readings.
The GPT-6 card author derived the application with
the isolated frequency and the ten-vertex check. No
independent verification record is filed.

**Dependency roles.** Sections 1–3 of the proof of
[[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_index|L15881]] give the reduction with
shortened intervals under Bourgain's Theorem 4, used
there uniformly on smooth families with common upper
derivative bounds and lower bounds in orders two to
four. The library checked that theorem's statement.
Its dependence on the phase is an explicit assumption.
[[../library/robert_sargos_2003_third_derivative_test/theorem_1|Robert and Sargos, Theorem 1]]
supplies the mean for $-H'F$ on each band of auxiliary
frequencies and $-F/2$ at the unit frequency. The
library checked the statement. Neither published proof
is rederived here.

## How to verify

Check the sign of the third derivative in the
[proof](_proof.md), the factor $(H')^{-1/9}$, and
the two choices of $n_0$. The [[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/evidence/_index|exact tests]]
include the intersections at which $n_0$ changes formula.

## Roadmap

The stated range follows on the two analytic inputs.
A further shortening would require checking the
level comparisons with its new parameters.
