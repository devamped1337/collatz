---
name: theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/evidence
desc: |
  Check ternary residues by count, interpolation on a finite
  grid and examples of separated groups of dates.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/evidence

[[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|..]]

[[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take a few seconds or less. Pass
`--quick` for the smaller tests.

The full run enumerates residues through word length seven,
small polynomial and precision choices, and the grouped
substitutions. Quick mode lowers the maximum length to five
and restricts the coefficients and groups. Both also use a
counterexample with an unrestricted starting residue.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the uniform estimates.
