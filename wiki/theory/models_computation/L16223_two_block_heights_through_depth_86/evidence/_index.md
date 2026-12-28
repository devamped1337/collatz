---
name: theory/models_computation/L16223_two_block_heights_through_depth_86/evidence
desc: |
  Recompute the populations and the record heights
  using integer comparisons only.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/L16223_two_block_heights_through_depth_86/evidence

[[theory/models_computation/L16223_two_block_heights_through_depth_86/_index|..]]

[[theory/models_computation/L16223_two_block_heights_through_depth_86/evidence/main.py|main.py]]: ...

***

Run the
[[theory/models_computation/L16223_two_block_heights_through_depth_86/_index|height search]]
from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/L16223_two_block_heights_through_depth_86/evidence/main.py
```

Allow about half an hour on one core with a C++17 compiler
supporting unsigned 128-bit arithmetic. The short run
with `--quick` stops after 73. It does not verify the
records at 85 and 86. The full check reconstructs the
residues, verifies the steps, and compares counts on every
overlap. It compares minima when both searches find survivors.
