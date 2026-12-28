---
name: theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/evidence
desc: |
  Test two and three independent schedules of swaps, the returning
  points, period, distance and denominator divisibility.
tags: []
sources: []
created: 2026-12-26T22:58:47Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/evidence

[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|..]]

[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/evidence/main.py
```
Add `--quick` for the smaller sample. Both modes use exact integers
and rational numbers. Allow a few seconds.

Use all twenty primitive binary words of lengths two to four. For
each word take the lists $(5,7),(11,13),(5,7,11)$, or just $(5,7)$
in quick mode. Compose the returning point both directly and by
adding the separate changes. Check the least period, odd fraction
and divisibility by the least common multiple of the single moduli.
Count the isolated swaps and bound the cyclic edit distance,
computed by dynamic programming, from both sides.

These checks test finite steps in
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof|the proof]].
This does not test the pole or height arguments in the lower bound.
