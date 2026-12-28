---
name: theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/evidence
desc: |
  Check every graph increment and both sharp examples.
  Exhaust the live words at lengths seven and eight.
  Compare the lift with shortcut iteration.
tags: []
sources: []
created: 2026-12-27T07:27:23Z
updated: 2026-12-27T07:27:23Z
---

# theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/evidence

[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|..]]

[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/evidence/main.py
```
or add `--quick`. Both modes use exact Python integers and
the shared evidence tools. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]]
check the growth inequalities and iterate all sixteen odd
sites below 33. Recompute the suffix table and compare
mantissas by clearing denominators. For the certificate
in [[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_proof|Section 2 of the proof]]
check the nine initial pairs, label overlap, the three
increments on all 81 edge pairs and the maxima. Starting
at index zero, direct lift iteration must give the following
signed results.

| Starts | Bits | $D$ | $P$ | $U$ |
| --- | ---: | ---: | ---: | ---: |
| 1033, 505 | 26 | 4 | 0 | 2 |
| 7, 9 | 4 | -1 | -1 | 1 |

Generate every binary word of each length and retain the
live words and zero. For length seven check both signed
histograms, the number of negative terms and the two
inequalities. For length eight test the equivalence of
the six-mark rule with exactly one live row.

| Bits | Live words | Ordered pairs including zero |
| --- | ---: | ---: |
| 7 | 9 | 100 |
| 8 | 11 | 144 |

Finally compare $R^{J_t(y)}y$ with $2^t T^t y$ at dates
zero through 20 for all starts from one through 1024,
or through 64 in quick mode. The finite comparisons do
not test graph coverage for arbitrary orbits, any limit
or the imported probability estimates.
