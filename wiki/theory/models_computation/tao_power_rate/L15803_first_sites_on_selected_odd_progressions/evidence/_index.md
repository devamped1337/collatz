---
name: theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/evidence
desc: |
  Check the variance identity, the two-block counts and
  recovery of words from actual descending trajectories.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/evidence

[[theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/_index|..]]

[[theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes test covariance identities for 15 rows at
length 80 and compare two evaluations of an exact count
on a complete set of continuations. Full mode adds length
160. A finite example uses repeated descending blocks
1100 and two lengths with a short guard. Quick mode tests
two moduli there and full mode seven. Altering a modulus
breaks the equality. The example tests the arithmetic of
the floor formulas, without a claim that these finite
parameters lie in the asymptotic range.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
