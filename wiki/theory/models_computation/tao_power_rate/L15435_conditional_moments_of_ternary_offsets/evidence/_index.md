---
name: theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/evidence
desc: |
  Test the lift recurrence against complete word enumeration
  in a cyclotomic ring, including incomplete trit segments.
tags: []
sources: []
created: 2026-12-26T07:59:37Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/evidence

[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|..]]

[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/evidence/main.py
```

or add `--quick`. Either mode takes about a second or less.

At length eight use words whose first one, if any, is at an odd
position. The alphabets of counts zero, one, and two have sizes
one, four, and sixteen. Subtract the first numerator at each
label and divide by three. The quick lists of counts are
$(1,0,2)$ and $(2,1)$. The full run adds $(0,2,2)$,
$(1,2,0,1)$, and $(1,1,2)$.

On each prefix enumerate the combined numerator from the one
positions in the entire string. Compare its character sums to
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|the one-block lift recursion]]
at every root on the observed trits and every possible frequency
of the remaining trits. Also stop after the first trit of each
two-count block at frequency zero. Common word denominators and
previous trit factors cancel. For $N$ the power of three at
the full depth, integer coefficient arrays are compared modulo
$1+X^{N/3}+X^{2N/3}$. The number of comparisons is checked
from the depths. These tests do not verify an entropy estimate
or an infinite limit.
