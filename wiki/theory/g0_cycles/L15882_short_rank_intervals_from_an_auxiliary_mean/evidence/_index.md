---
name: theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/evidence
desc: |
  Check both endpoints of the auxiliary band and
  the outer level inequalities on the polytope for
  1/250 <= kappa <= 3/100.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/evidence

[[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_index|..]]

[[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/evidence/main.py
```
or add `--quick`. Both modes use Python rational
arithmetic and take under a second in the test
environment.

For the [[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_proof|proof of L15882]],
quick mode evaluates the six vertices of (1). Full
mode adds the four edge intersections with
$2q_0=-\tau/3$. The program checks all four terms
of the mean at the two extreme band exponents and
computes the sieve cost from its volume, both spacing
counts, and the Cauchy factor. It tests the length
conditions, the sign of $t+r_0$, and both level
comparisons. The minimum slack of the last comparison
of (4) is $225959/103656000$.

These are parameter checks. They do not prove the
analytic inputs or the reduction to the finite list.
