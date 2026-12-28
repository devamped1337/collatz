---
name: theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/evidence
desc: |
  Evaluate the real and integer spacing costs and
  both level comparisons at rational vertices. Test
  both length ranges for the gap sums.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/evidence

[[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_index|..]]

[[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/evidence/main.py
```
or add `--quick`. Both modes use Python rational
arithmetic and take under a second in the test
environment.

The program checks the substitutions of Section 6 of
the [[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_proof|proof of L15881]].
Quick mode uses the three vertices for $s=482/303$.
Full mode also uses the six vertices for $s=35/22$.
Both compute the exponent in (9) from the volume,
the two pair counts, and the prefactor. They test
(10) and the inner estimates at the successive endpoints
in $v,w,\alpha$, including both length tests in (16).
In the longer case the minimum margin of the last
comparison of (16) is $1/2121$.

This checks finite arithmetic. The argument reducing
the inequalities to vertices, the analytic premise,
and the asymptotic estimates require separate reading.
