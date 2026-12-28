---
name: theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/evidence
desc: |
  Compare corrected and plain inverse rows against the
  forward map, with and without the low indices. Test
  whether finite unordered trees separate unit targets.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/evidence

[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_index|..]]

[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/evidence/main.py
```
or add `--quick`. Both modes use the repository tools, integers,
and exact fractions. Allow a few seconds.

For each domain and $\alpha=-2,0,1$, the program takes all
retained targets through 48, at every depth $n$ from zero
through eight. It sums the squared column weights of
$(P^*/R)^n$ by following each source through $n$ steps,
discarding paths that leave the domain. Sources through
$48\cdot2^n$ suffice because an inverse step at most doubles
the target. An independent recursion checks the result
against (1) of
[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_proof|the row proof]].
The same comparison tests the plain rows using the actual
odd counts instead of the endpoint ratios. The quick run
stops at four steps.

For each $1\le j\le6$, the program then constructs unordered
trees of depth $3j$ for the first $3^j$ sites in each domain.
It checks that equivalent roots in these lists are equal or
both divisible by three. The quick run stops at $j=3$.
This tests [[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/components|the trit argument]]
on finite lists only. No depth estimate for general targets
is inferred. These checks do not establish a radius, a
limiting density, or a similarity of infinite operators.
