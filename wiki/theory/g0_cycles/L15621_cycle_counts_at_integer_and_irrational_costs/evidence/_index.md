---
name: theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/evidence
desc: |
  Test exact prefix changes, denominator loss, first periods, edit
  counts, rotation classes and the integer comparison for the entropy
  exponent.
tags: []
sources: []
created: 2026-12-26T22:57:58Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/evidence

[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/_index|..]]

[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/evidence/main.py
```
Add `--quick` for the smaller sample. Both modes use exact integers
and rational numbers. Allow a few seconds.

For $001,110,01$ use two through seven edits with four choices of
the first two positions. Quick mode takes $001$ only. Verify the
weight and least period, compute the cyclic distance by dynamic
programming, subtract the two prefix numerators and compare the
resulting reduced denominator with direct evaluation. Check the
lower bound after restoring the unchanged point. The four choices
give three rotation classes at two edits and four at each larger
edit count.

The integer inequality $2^{1288}<5^{395}3^{237}$ verifies the
entropy comparison at $5/8$.

These checks test finite steps in
[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/_proof|the proof]].
The checks do not prove the asymptotic counts or certify the two
input theorems about gaps.
