---
name: theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/evidence
desc: |
  Test return lengths, least periods, and reduced frequencies,
  the lattice estimates for two strips, and the exponents.
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/evidence

[[theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/_index|..]]

[[theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository environment.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/evidence/main.py --quick
```

Allow a few seconds. Both modes use exact integer and rational
arithmetic. For every marked binary word containing a one
through length fourteen, compute the rational fixed point,
iterate to its first return and compare the two odd frequencies.
Doubling the word must give the same fixed point. The examples
include both signs with $c<n$ and $n$ below the word length.
Quick mode stops at length twelve.

For $r=\log(2)/4$ and $\log(2)/8$ test strip membership by
comparing integer powers through $j=512$ ($192$ in quick mode).
For every contiguous group of at least three strip points test
the [proof's](../_proof.md) area estimate or the primitive line
direction and its gap, as applicable. Also test the count of
primitive points in each initial interval. Both modes check the
rational arithmetic for the displayed powers. These tests do
not establish the asymptotic bounds or the external estimates.
