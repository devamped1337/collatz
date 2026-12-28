---
name: theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/evidence
desc: |
  Test trimming, cells in a cluster, extremal one-odd
  laps and rational bounds for the constants.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/evidence

[[theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/_index|..]]

[[theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/evidence/main.py
```

The [program](main.py) uses the shared tools and the Python
standard library. It needs no input files. Both modes use
exact arithmetic and take seconds. Pass
`--quick` for the smaller tests.

Both modes check the constants by integer powers and
the one-odd family through length 128. They enumerate
pairs of marks and cell tests on binary words through
length nine in full mode and six in quick mode.

These are finite checks of steps and examples. The
[proof](../_proof.md) is the basis for the infinite statements.
