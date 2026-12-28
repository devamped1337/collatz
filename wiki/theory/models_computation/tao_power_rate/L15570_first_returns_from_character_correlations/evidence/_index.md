---
name: theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/evidence
desc: |
  Check the branch matching rule, weights and composition
  of first returns, truncation and the pair with one.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/evidence

[[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_index|..]]

[[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take a few seconds or less. Pass
`--quick` for the smaller tests.

Full mode tests words through length ten and signed shifts
from minus 24 to 24. It checks all 2047 nonempty subsets
of the integers from minus three to seven for composition
through twenty steps, then the first-hit formula for each
shift from three to 200. Both modes check disjoint cycles
and removal of long classes. Quick mode uses shorter depths
and fewer shifts and subsets. All phases in the finite
return composition are represented by powers of the
imaginary unit.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
