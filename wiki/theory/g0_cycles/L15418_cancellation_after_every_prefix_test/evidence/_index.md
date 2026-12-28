---
name: theory/g0_cycles/L15418_cancellation_after_every_prefix_test/evidence
desc: |
  Exact recovery of exterior and gcd counts by inclusion-exclusion
  on interior failures. A forced completion tests the limitation
  on conditioning.
tags: []
sources: []
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15418_cancellation_after_every_prefix_test/evidence

[[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_index|..]]

[[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15418_cancellation_after_every_prefix_test/evidence/main.py
```
or add `--quick`. Both modes take about a second with the
repository tools and integer arithmetic.

For each row divide the prescribed interval into three-bit
blocks. The table gives length, weight, initial position from
zero, number of blocks, survivors, and words that pass the
exterior and endpoint tests but fail in every interior.

| Length | Weight | Start | Blocks | Survivors | All fail |
| --- | --- | --- | --- | --- | --- |
| 12 | 8 | 0 | 2 | 85 | 20 |
| 15 | 10 | 3 | 3 | 476 | 12 |
| 17 | 11 | 1 | 4 | 961 | 0 |
| 18 | 12 | 3 | 4 | 2652 | 12 |

The quick run keeps the first two rows. Compare direct enumeration
with the [[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_proof|prefix expansion]].
For each proper subset of required failures, keep one copy of
each configuration outside a missing block. Count its completions
by the affine congruence in that block for every divisor of $D$.
Add the term with all failures, then recover atoms by descending
divisibility. In the first row the suffix $110000$ forces six
initial ones and gcd five.

The tests concern the unrestricted survivor counts before removing
powers. Neither mode checks the analytic error, its uniformity,
or convergence as the length grows.
