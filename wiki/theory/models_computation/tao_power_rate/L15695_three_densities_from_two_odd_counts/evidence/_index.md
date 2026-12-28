---
name: theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/evidence
desc: |
  Test the two inclusive count inequalities by exact
  products and the partition by each suffix parity.
  Include two even departures and a zero-length suffix.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/evidence

[[theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/_index|..]]

[[theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
A full run takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/evidence/main.py --quick
~~~

The full run checks $1\le x\le2800$ at dates $2\le n\le55$.
Quick mode uses $x\le128$ through date 30 and continues
73 and 91 through date 55. In each complete range the
upper bound on $x$ includes every possible selection by
$3^{n}x^2\le4^n$. The two longer paths include equal counts
at $x=73,n=44$. For $x=91$ the earliest tilted minimum
through date 55 occurs at date 55. This finite minimum
differs from the global one.

Take the first minimum by comparing the sixteenth powers of
the tilted heights. Compute $b(x)$ by integer comparisons.
Multiply the odd correction factors exactly as fractions
and compare $e^{2F_s(d)}$ with $e^{2\chi}$ after clearing
denominators. Multiply the lower end by
$(4/3)^{1+J_n-J_{n-2}}$ to get the upper end. This also
checks the ceiling test when the last two steps straddle
the cut or precede it. For $s\ge2$ this is exactly
[[theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/_proof|the interval in (5)]].

For every binary suffix word of length 12, eight in quick
mode, subtract the initial value of $F$ and use units of
$c/2$. Test the number of covering intervals separately
for each parity at each integer between the extreme
endpoints and one unit beyond. The endpoints are integers,
so these tests also determine the coverage between endpoints.

The three input ranges need only be ordered for sufficiently
large dates. The checks concern the cut and window identities,
not the ordering at small dates, the normal approximation,
or the limiting masses.
