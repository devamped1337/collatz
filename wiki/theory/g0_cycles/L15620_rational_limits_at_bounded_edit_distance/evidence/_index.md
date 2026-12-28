---
name: theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/evidence
desc: |
  Check the support and degree inequality for cyclic recurrences over
  the field with 61 elements.
tags: []
sources: []
created: 2026-12-26T22:57:58Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/evidence

[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_index|..]]

[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/evidence/main.py
```
Add `--quick` for the smaller sample. Both modes use exact integers.
Allow a second.

For $t=2,3,4,5,6,10,12$ enumerate every nonempty subset of
$\{0,\dots,t-1\}$. Quick mode uses the first three values. Each $t$
divides $60$. Find all $t$ distinct roots of unity modulo $61$.
Evaluate the polynomial having coefficient one on the subset and
zero elsewhere. The number of nonzero values is the degree remaining
after cancellation against $1-Y^t$. Check that this number times the
size of the subset is at least $t$.

These checks test finite steps in
[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_proof|the proof]].
This tests a finite-field instance of the recurrence argument. It
does not address the height estimate or extraction of a finite list.
