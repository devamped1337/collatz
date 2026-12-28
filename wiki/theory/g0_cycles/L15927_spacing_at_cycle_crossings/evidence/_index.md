---
name: theory/g0_cycles/L15927_spacing_at_cycle_crossings/evidence
desc: |
  Enumerate simultaneous inverse paths and binary
  prefixes. Check exact bounds for the residue classes
  and their spacings over a full period.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15927_spacing_at_cycle_crossings/evidence

[[theory/g0_cycles/L15927_spacing_at_cycle_crossings/_index|..]]

[[theory/g0_cycles/L15927_spacing_at_cycle_crossings/evidence/main.py|main.py]]: ...

***

Run from the repository root. Both modes perform all
checks, taking a few seconds with Python integers and
fractions and the shared tools.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15927_spacing_at_cycle_crossings/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15927_spacing_at_cycle_crossings/evidence/main.py --quick
~~~

The [program](main.py) checks the visit to one by date
511 for every positive odd start below 870. It checks
the bounds on the correction factors at the lower
endpoints for $M$ in the [proof](../_proof.md).

For each inverse limit retain all pairs of paths through
25 odd predecessors. Extend one trit at each step to
test both unit conditions. At the last depth keep that
trit without another inverse step. Project away the last
trit only for the preliminary test at ratio $9.47$.

For the two refined tests extend one bit per shortcut
through depth 16 on both forward paths. Combine each
surviving binary class with each distinct ternary class
by modular inversion. The broad test gives 34 binary
and 4290 ternary classes. Check the two smallest broad
representatives against the bounds used in the proof.
For the cyclic spacings append the first three entries
plus the modulus before taking the minima. The narrow
spacing is used only under its additional peak bound.

These tests give necessary conditions on the lower
sites. They do not produce any cycle. The equality
argument in Section 2 needs no computations.
