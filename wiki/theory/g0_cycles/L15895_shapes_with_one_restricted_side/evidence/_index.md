---
name: theory/g0_cycles/L15895_shapes_with_one_restricted_side/evidence
desc: |
  Check both triangle comparisons on fourth-root
  sequences and the orientation and injectivity
  for each permitted side on a finite grid.
tags: []
sources: []
created: 2026-12-27T03:53:13Z
updated: 2026-12-27T03:53:13Z
---

# theory/g0_cycles/L15895_shapes_with_one_restricted_side/evidence

[[theory/g0_cycles/L15895_shapes_with_one_restricted_side/_index|..]]

[[theory/g0_cycles/L15895_shapes_with_one_restricted_side/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15895_shapes_with_one_restricted_side/evidence/main.py
```
or add `--quick`. Both use Python integers and take
a few seconds or less.

For Section 1 of the [[theory/g0_cycles/L15895_shapes_with_one_restricted_side/_proof|proof of L15895]]
take all sequences of fourth roots of unity starting
at one of lengths two through four, through three in
quick mode. For every integer width up to the length,
compute the weighted correlation square at all four
quarter-period twists. Independently sum the squares
of moving sums for each index difference and compare
both real and imaginary parts. Check every translate
of the triangle that meets the correlation support
against the centered sum.

For Section 4 take $K=8$, or $5$ in quick mode.
Enumerate all $0<a<b<c\le2K$ and $0\le j<K$. For
each of the four sides check the sign classes, the
oriented gap, the endpoints, and the number of
distinct translated images. This tests the indexing
for all such triples without imposing the strip.

These tests do not check the analytic estimates,
Fourier inversion, or the asymptotic count.
