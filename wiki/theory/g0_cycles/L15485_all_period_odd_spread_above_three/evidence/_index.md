---
name: theory/g0_cycles/L15485_all_period_odd_spread_above_three/evidence
desc: |
  Interval checks for the complete period range, an exact
  enumeration of the three local cases, rotation counts and
  a rational cycle with two indices at each reduced rank.
tags: []
sources: []
created: 2026-12-26T08:29:38Z
updated: 2026-12-26T08:37:50Z
---

# theory/g0_cycles/L15485_all_period_odd_spread_above_three/evidence

[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|..]]

[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/evidence/main.py|main.py]]: ...

***

Run [the checks](main.py) for [L15485](../_index.md) from
the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15485_all_period_odd_spread_above_three/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15485_all_period_odd_spread_above_three/evidence/main.py --quick
~~~

Both modes take about a second or less.

## Scope

- Use 160-bit Arb intervals with exact decimal inputs to check
  the constants in the [finite estimate](../finite_sums.md) and
  the [cycle proof](../_proof.md). These include the lower
  bound on the number of single bits, the coefficient loss
  on all 128 layers, the two slopes, and the final strict
  inequality and its derivative at the lower cutoff.
- Enumerate all choices of costs in $[-3,3]$ from a zero in
  each of the three groups of active positions. The odd
  multiplier $q$ does not affect divisibility by a power
  of two. Every integral path ends at zero after the
  inactive step.
- Compute the odd cycle starting at $148813/6487$ in the
  sharpness remark of
  `paper/parts/p05_non_reaching_orbits/cycles.tex`
  (`rem_cycles_sharpness`). It has ten odd indices
  but only five ranks. Check the rank translations, doubling
  and normalized recurrence using exact fractions. Its
  large denominator keeps it outside the exclusion.
- Test every start and length through one lap for the phase
  steps $7/12,24/41,31/53,55/94,179/306$. Check the group
  lengths and active counts after subtracting marked pairs.
  Quick mode uses the first two rotations.

The rotation samples are tests of the identities. They are
not integer cycle data. The checks do not repeat the large
finite exclusion of L13714 or the certificates underlying
L14700. The [card](../_index.md) states the roles of these
inputs.
