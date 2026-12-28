---
name: theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/evidence
desc: |
  Compare inverse words with actual parity prefixes.
  Check every shift for one pair of forms, the resulting
  parity votes, and the per-coordinate incidence bound.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/evidence

[[theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/_index|..]]

[[theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/evidence/main.py|main.py]]: ...

***

Run at the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/evidence/main.py
```

Allow a few seconds. At depths $5$ through $10$ the
program enumerates every parity word, constructs the
point reaching zero, and compares its low bits with
integer iteration. It makes all copies of the pair
$9u+4,3u+1$ using the congruence in (5), including
non-strict copies. It tests both next bits and the
incidence bound by actual prefix classes for each count.
With `--quick` it stops at depth seven. The arithmetic
is integral and rational. Neither the abundance of
strict arrivals at large depths nor the asymptotic
dictionary or morphic results are certified by these tests.
