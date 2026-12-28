---
name: theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/evidence
desc: |
  Test the two-factor example and every cut on short label
  strings. Compare reversed lifts with the direct phases
  and detect new characters by the first carry.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/evidence

[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_index|..]]

[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository tools installed.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/evidence/main.py
```

Both modes take a few seconds or less and use exact integer
and rational arithmetic. For the
[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_index|two labels on words of length twenty]],
the program checks numerator splitting and both strict tests,
counts offsets on the whole ternary quotient, and compares
the maximum row with the products at every internal cut and
the lower bound from keeping one initial choice.

For the [[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/paths|reversed lifts]]
use blocks of length four with all sequences of counts from
$\{0,1,2\}$. Project by two and check the direct phases,
the bijection of paths with characters, and the new character
test by the first carry. Both enumerations use one through
four labels, or one through two with `--quick`. They do
not test the occupation limits, entropy bounds, or any
infinite density assertion.
