---
name: theory/models_computation/tao_power_rate/L15817_rational_patterns_in_positive_sets/evidence
desc: |
  Test equal-count words, spacer contributions, rational
  corrections and ranks of finite families.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15817_rational_patterns_in_positive_sets/evidence

[[theory/models_computation/tao_power_rate/L15817_rational_patterns_in_positive_sets/_index|..]]

[[theory/models_computation/tao_power_rate/L15817_rational_patterns_in_positive_sets/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15817_rational_patterns_in_positive_sets/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes check block probabilities and corrections
with exact fractions. Full mode takes six blocks and
all subsets of a three-dimensional binary cube. Quick
mode takes four blocks and two dimensions.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
