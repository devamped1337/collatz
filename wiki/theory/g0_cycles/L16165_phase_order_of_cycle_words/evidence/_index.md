---
name: theory/g0_cycles/L16165_phase_order_of_cycle_words/evidence
desc: |
  Check phase discrepancies on cyclic intervals, reference
  blocks at both endpoint conventions and the finite bounds.
tags: []
sources: []
created: 2026-12-27T10:47:33Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16165_phase_order_of_cycle_words/evidence

[[theory/g0_cycles/L16165_phase_order_of_cycle_words/_index|..]]

[[theory/g0_cycles/L16165_phase_order_of_cycle_words/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16165_phase_order_of_cycle_words/evidence/main.py
~~~

Allow a few seconds. The program uses the repository checker
and Python integers, with the arithmetic from
`L16164_height_and_mechanical_edits/evidence/util/ceiling_words.py`
in this area.

**Finite words.** Through eight odd departures, take all 204
ceiling necklaces including powers. For each cyclic interval
compare the actual number of ones with the contribution of the
phase fibers. Check the variation of the fiber totals, the number
of mixed fibers and both contributions to the discrepancy.
For each reduced slope, use the Euclidean recurrence for the
convergents and compare the prefix floors at every grid phase
under both conventions for ties. At most one prefix may change.

**Numerical bounds.** Enclose the logarithms with 256 binary
places and follow the common continued fraction until the first
denominator at least $2^{44}$. Reconstruct the three shortened
columns, three principal columns and the multiples with three
and twelve copies. For these eight rows compute the visibility
term from the actual integer difference of powers. On a single
copy the phase column bounds one mismatch count. On multiple
copies it bounds the sum $L$ of two counts, using
$2\lfloor L/4\rfloor$ for the smaller count and $L$ for the
base shift. The exchange test rounds $\sqrt{2K}$ upward.

The six larger columns use a positive lower bound for the
logarithm difference and hence an upper bound on the visibility
term. The program compares every field of both tables with
the computed values. With `--quick` it takes through four odd
departures, the first six small rows and the first large row.

These are necessary bounds. The checks establish neither
attainability at denominator one nor the asymptotic estimates.
