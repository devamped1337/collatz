---
name: theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/evidence
desc: |
  Compare all matching durations by padding, then test joint
  frequencies and centered moments on each composition layer.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/evidence

[[theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/_index|..]]

[[theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/evidence/main.py|main.py]]: ...

***

Run with Python and the shared tools from the repository
root. The full check takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/evidence/main.py --quick
~~~

Use integer arithmetic for all positive compositions
through total 13, or 9 in quick mode. The checks cover
the finite identities in
[[theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/_proof|Sections 1, 3, and 5 of the proof]].
They do not bound the probability of a new partner or
verify the asymptotic entropy estimates.

Compute records from gap lists by updating the numerator
over the power of two at each step. Compare the complete
set of matching lists of no greater duration after padding
with the forward class computed by appending parity bits.
For each partner check agreement past the last prefix
with both final letters, the recovered gaps, and the
number of padding zeros. Include errors larger than
the number of gaps.

For every count and cut compare the joint atom
multiplicities for the first gap with the longer
record and the next gap with the shorter record.
Sum the first three powers of $nT-rs$ to check the
centered moments, including both signs of the cubic.

| Check | Quick | Full |
| --- | ---: | ---: |
| Strictly shorter competitors | 539 | 18,200 |
| Distinct tied competitors | 70 | 6,324 |
| Duration savings above the count | 80 | 1,650 |
| Joint frequency and moment comparisons | 165 | 455 |
