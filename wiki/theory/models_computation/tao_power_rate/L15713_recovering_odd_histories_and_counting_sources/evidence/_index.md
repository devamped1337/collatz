---
name: theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/evidence
desc: |
  Compare inverse marginals with exact continuation
  weights. Check the correspondence between sources and
  prefixes and the spacing of starts in each class.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/evidence

[[theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/_index|..]]

[[theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/evidence/main.py|main.py]]: ...

***

Run at the repository root with Python and the shared tools.
Allow a few seconds for the full calculation.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/evidence/main.py
~~~

For every depth-$k$ record, take its odd representative
below $2\cdot3^k$. Use gaps one through five. Compare
eligibility by actual inverse divisions with eligibility
by the affine offset. For prices $1,4,32$, test each
first-gap numerator against the shorter sum after pricing
the parent, including parents with no continuation.

For odd targets below the indicated ceiling compare the
power-of-four test to the prefix test for every $j\ge2$,
without imposing a visit condition. Separately enumerate
all parity and trit prescriptions on one block of nine
consecutive quotients by $2^h$, starting at quotient
17. Compare starts spaced by $2^2 3^2$ after two steps
and check the bound for the full affine translation.

| Quantity | Quick | Full |
| --- | ---: | ---: |
| Depth | 2 | 3 |
| First-gap comparisons | 45 | 135 |
| Empty continuations | 15 | 45 |
| Target ceiling | 2,048 | 16,384 |
| Scaled pairs | 374 | 3,438 |
| Parity length | 5 | 8 |
| Prescriptions | 288 | 2,304 |

Use `--quick` for the smaller bounds. These tests of
the [[theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/_proof|proof]]
give no estimates for infinite sums, visitor frequencies,
or the exceptional sets.
