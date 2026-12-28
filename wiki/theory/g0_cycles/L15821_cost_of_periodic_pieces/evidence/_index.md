---
name: theory/g0_cycles/L15821_cost_of_periodic_pieces/evidence
desc: |
  Test the two projections of an alignment, discrepancy
  at a change of period and examples with a high start.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15821_cost_of_periodic_pieces/evidence

[[theory/g0_cycles/L15821_cost_of_periodic_pieces/_index|..]]

[[theory/g0_cycles/L15821_cost_of_periodic_pieces/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15821_cost_of_periodic_pieces/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

For every binary period through length three, use all
alignment strings on the five column types through
length five in full mode and four in quick mode. Both
include the two-piece construction with no edits and
a separate test for changing density.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
