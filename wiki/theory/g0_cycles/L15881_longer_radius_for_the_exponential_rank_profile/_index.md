---
name: theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile
desc: |
  Assuming Bourgain's Theorem 4 uniformly on smooth
  families, the normalized fourth moment on 2^(j/K)
  stays subpower through radius K^(785/482). Intervals
  of length O(K^(1-kappa)) save K^(3 kappa) through
  exponent 57/35 - 11 kappa/35 for 0 <= kappa <= 1/250.
tags: []
sources: []
id: L15881
statement: |
  Assume Bourgain's Theorem 4 (3.19) uniformly for smooth
  real normalized phases on [1/2,1] with common positive
  lower bounds on absolute derivatives of orders 2 to 4
  and common upper bounds in each fixed order after removal
  of constants. For integer K>=2, fixed C>0 and epsilon>0,
  let I be an interval of integers in [0,K) of size at most
  C K^(1-kappa). Put S_I(t)=K^(-1) sum_(j in I)
  exp(2 pi i t 2^(j/K)). Then the integral of |S_I(t)|^4
  over |t|<=K^d is O_(C,kappa,epsilon)(K^(-3 kappa+epsilon))
  for (i) kappa=0 and d=785/482, or (ii) fixed
  0<=kappa<=1/250 and d=57/35-11 kappa/35. [map: none]
status: proved
tier: 0
depends_on: [L15668]
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_proof|_proof]]: Localize both frequency changes and the restricted
mean. Use all three real spacing conditions for the
inner mean, transforming high gaps once more when
the harmonic sum is too long for the direct test.

[[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/evidence/_index|evidence/]]: Evaluate the real and integer spacing costs and
both level comparisons at rational vertices. Test
both length ranges for the gap sums.

***

**One more transform in a spacing count extends the
fourth moment to radius $K^{785/482}$ under a uniform
exponential sum estimate.**

## Statement

Assume [[../library/bourgain_2017_decoupling_exponential_sums_riemann_zeta/theorem_4|Bourgain's Theorem 4, (3.19)]]
uniformly for smooth normalized real phases on $[1/2,1]$
with a common positive lower bound on the magnitudes
of derivatives two through four and common upper bounds
in each fixed order after subtracting constants.

Let $K\ge2$ be an integer. For fixed $C>0$ let $I$
be an interval of integers in $[0,K)$ with
$|I|\le C K^{1-\kappa}$. Put
$$
  S_I(t)=\frac1K\sum_{j\in I}\exp(2\pi i t2^{j/K}).
$$
For every $\varepsilon>0$,
$$
 \int_{-K^d}^{K^d}|S_I(t)|^4\,dt
       \ll_{C,\kappa,\varepsilon} K^{-3\kappa+\varepsilon}
$$
in each of the following cases.

| Fixed $\kappa$ | $d$ |
| --- | --- |
| $0$ | $785/482$ |
| $0\le\kappa\le1/250$ | $57/35-11\kappa/35$ |

## What it says

The first row includes the full progression. Its
exponent exceeds $57/35$ by $1/16870$. At the longer
radius some sums over gaps are too long for direct use
of the input theorem. Their transformed phases tend
after scaling to a reciprocal function. This puts the
dual sums in the theorem's range.

The second row saves three powers of the relative
interval length at the indicated scale. The normalization
is always $1/K$. The [[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_index|shape and signed target bounds]]
use the resulting estimate on four different intervals.

## What it does not give

There is no explicit numerical constant. No fourth
moment of a perturbed progression or bound on the
height of a cycle follows here. The larger radius in
the first row carries no saving for positive $\kappa$.

## What was on file and what is new

L13713(c2) gives the asymptotic exponent $3503/2159$.
L15668 reaches $1301/801$ with its own analytic estimates.
The [proof](_proof.md) uses the latter's integer count,
retains all three conditions on the real pairs in the
inner mean, and localizes the shifts in the outer mean.

**The search behind "new".** On 2026-12-27 a targeted
comparison covered the ledger, cycle theory and research,
the research frontiers, the library index, and related
claim drafts. Search terms included fourth moment,
geometric progression, $3503/2159$, $1301/801$, $57/35$,
and $785/482$. This compares the indicated estimates.
No literature priority search was made.

## Standing

Proved, tier 0, conditional on the stated analytic input.
GPT-6 working arguments supplied the selected mean,
short intervals, and final transform. Independent GPT-6
readers distinct from the source writers and card author
read the spacing arguments. One checked the replacement
integer count and the cutoff $2/11$, another checked
the longer radius, and a source reader checked the
applicability of the cited estimates. These readings
concern the arguments before transcription. The GPT-6
card author derived the reductions in Sections 1–6 and
checked the rational comparisons. No independent
verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** [[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_index|L15668]]
supplies estimates (1)–(3), the integer count (6), and
the differencing and sieve through (13) in its proof.
[[../library/bourgain_2017_decoupling_exponential_sums_riemann_zeta/theorem_4|Bourgain's Theorem 4]]
bounds sums at scales $B$ from $T^{17/42}$ to $\sqrt T$
in both rows, on the second phase and on direct or
transformed gap sums. The library checked the statement.
The dependence of the constant on the phase is not
itemized there. We assume the uniformity above. Neither
the published proof nor the input estimates of L15668
are rederived here.

## How to verify

Check the shortening factors in (8)–(9) of the
[proof](_proof.md), the cutoff in (11), the subtraction
of an integer in (14), and the sign of the negative
dual frequencies in (15). The [[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/evidence/_index|rational tests]]
evaluate the parameter inequalities at all vertices.

## Roadmap

The two bounds follow under the uniformity hypothesis.
The [[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_index|range through $\kappa=3/100$]]
uses a separate auxiliary mean.
