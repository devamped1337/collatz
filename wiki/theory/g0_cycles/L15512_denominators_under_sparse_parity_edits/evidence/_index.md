---
name: theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/evidence
desc: |
  Exact orbit, orientation, and constant-term tests for
  every circular tile interval of five finite families.
  Cases with cancellation test the need to choose the tiling.
tags: []
sources: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/evidence

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|..]]

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/evidence/main.py
```
or add `--quick`. Both modes use integer and rational arithmetic
and take a second or so.

For $B=0,1,01,101,0011$ take each ordered list of two through
five tiles from $\{B,0,1\}$, removing duplicate choices of tile.
Keep those whose full word is primitive. The program computes
the fixed point by the carry formula, then iterates the actual
map to check parities, reduced denominator, and least return.
For every circular interval of whole tiles up to a lap it
checks the oriented affine relation between the endpoints in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the tiling proof]].
A zero relative constant must occur exactly on powers of $B$
in forward order. Some lists allow such an interval containing
a defect, so they could be retiled.

Of 1079 primitive lists, 887 exclude cancellation on all
defect-containing intervals. The quick run through four tiles
gives 282 of 329. These counts include different markings
and tilings of the same word. The checks concern the finite
identities. They do not test the limiting series, the arithmetic
theorems, or any asymptotic denominator bound.
