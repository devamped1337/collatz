---
name: theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/evidence
desc: |
  Check the 43 binary classes, all 64 odd departure formulas,
  and every strict subtraction choice through 54 shortcuts.
tags: []
sources: []
created: 2026-12-25T05:55:03Z
updated: 2026-12-25T05:55:10Z
---

# theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/evidence

[[theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/_index|..]]

[[theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/evidence/main.py
~~~

The default and `--quick` runs take a few seconds or less
and check the same certificates. The [program](main.py)
uses Python integers, exact fractions, and the repository
checker. A successful run ends with `ALL CHECKS PASS (109 checks)`.

The binary leaves in `ROWS` are witnesses from splitting
the starting residue by one more binary digit at each
shortcut. The replay uses their specified subtractions
without searching for a path. For each leaf it propagates
the numerator coefficients from Section 1 of the
[[theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/_proof|proof of L15302]],
checking parity, mark eligibility, the two move counts,
and terminal contraction. It compares the ranges and
congruences of all pairs of odd departure formulas.

The second certificate starts with the progression in
Section 4. The checker expands the allowed moves on affine
pairs, verifies the strict tests on both coefficients, and
checks the common value at time 54.

The program checks the finite path certificates. It tests no
instance of a nonempty forward closed set avoiding one.
The first-exit injection, compression of halving runs,
and choice of arbitrarily long rising continuations are
proved on paper. For the minimum bound see the
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence/_index|separate descent check of L15300]].
