---
name: theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/evidence
desc: |
  Check the strict incoming paths to an altered cycle and
  the two signs in the progression estimate using geometric
  waiting times modulo the period.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/evidence

[[theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/_index|..]]

[[theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/evidence/main.py
```

or add `--quick`. Both modes use integer arithmetic with the
standard library and repository harness. Allow a few seconds.

On $F$, check the cycle of odd period 41 through 1201 and
its eight heads. Invert from 1201 for lengths one through
18 (quick mode 12), retaining strict arrivals by sixteenth
power comparisons. Walk forward from all 152 odd starts
(quick mode 28), testing absence of earlier heads and the
affine size bound in §5 of the
[[theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/_proof|proof]].

Use $j=4,16,64$ and periods $1,2,8,13$ (quick mode $j=4,64$
and periods $1,8$). Over indices below $16j$ test the mode,
the positive sum, and the formulas for both the adjacent
difference and its change. For each starting index and
period sum the infinite progression exactly, first adding
geometric waits modulo the period and then subtracting
earlier terms in that residue class. Check the one-sided
bound for both rank spacings. For period one starting at
index 576, ranks 64 and 80 violate the corresponding absolute
bound. This tests the role of the sign for lists, without
assuming such a list arises from an orbit.

These checks do not test asymptotic estimates, existence of
escape, or the size of a least miss.
