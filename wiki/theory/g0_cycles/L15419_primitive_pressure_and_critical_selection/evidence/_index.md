---
name: theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/evidence
desc: |
  Direct orbit checks through length 18 and exact least periods,
  carries, denominators, and surviving rotations of five superpositions.
tags: []
sources: []
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/evidence

[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|..]]

[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/evidence/main.py
```
or add `--quick`. The full run takes about two seconds with the
repository tools and exact rational arithmetic. The quick run
takes under a second.

Enumerate every passing word through length 18, including shorter
words. At each of the 16,740 marks compute the rational fixed
point, check the actual parities and closure, and test (3) of the
[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_proof|cycle count and construction]] on
nonconstant words. The quick run stops at length 12 with 507 marks.

The construction tests use $(q_i)$ and $P$ as follows.

| Periods | Weight | Case |
| --- | --- | --- |
| 2 | 2 | Shortest slot period |
| 3, 5 | 5 | Five divides both $F_1$ and $B_2$ |
| 4, 9 | 4 | Composite periods, $\gcd(P,A)>1$ |
| 3, 5, 7 | 6 | Three slots |
| 3, 5, 7, 11 | 8 | Four slots and 13,860 bits |

The quick run keeps the first three. Compare the concatenated
carry with the sum of geometric fractions and check both
divisibilities after reduction. Find the first positive shift
that preserves the bits, then rotate at a minimum and check
survival and the denominator again. This does not test the
asymptotic bounds or uniform density.
