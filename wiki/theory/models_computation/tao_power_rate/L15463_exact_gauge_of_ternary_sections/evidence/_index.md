---
name: theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/evidence
desc: |
  Compare finite ternary sections with all positive starts
  reaching eight targets. Check the record cut and the
  conversion from duration to the number of ones.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/evidence

[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_index|..]]

[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/evidence/main.py
```

Both modes take about a second or less. The default maximum
date is 13. With `--quick` it is 8.

For $y=1,2,3,4,5,7,11,16$ the program takes every inverse
word at every date from zero to the maximum. It tests the
terminal congruence and finds every cut into a record and
a strict suffix using integer powers. It compares the resulting
starts, counts, offsets, and first visits with forward iteration
from all positive integers through $16$ times two to the
maximum date. This covers every possible start since each
step at least halves the current value.

At every positive count and offset it compares the sums over
dates with stopping at the last one and then summing the finite
geometric series of final zeros. The comparison uses the full
and the strict rows separately. All calculations are exact.
They test the finite decompositions in the
[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_proof|proof]].
They do not test any weak limit, asymptotic estimate, or
Hausdorff measure.
